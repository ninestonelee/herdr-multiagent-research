#!/usr/bin/env python3
"""고정한 GitHub·X 자료 10+10건으로 출처별 세 가지 경향을 검토한다."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import secrets
import shlex
import sys
import tempfile
import time

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve()
sys.path.insert(0, str(SCRIPT.parents[1]))
import run as base
base.SCRIPT = SCRIPT
SOURCES = SCRIPT.with_name("sources.json")
ROLES = ("github", "x")
EXAMPLES = {
    "github": [("로컬 하드웨어용 추론 엔진", [2, 4, 5]), ("디자인 자료를 에이전트 작업에 제공", [1, 8]),
               ("에이전트와 연결할 검색·편집 도구", [6, 9])],
    "x": [("계층형 에이전트 가시성", [5, 9]), ("여러 에이전트 사이의 협업 조율", [1, 6]),
          ("개발 세션 원격 운영", [3, 4])],
}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def analyze(cfg, role):
    start = time.time()
    data = base.load(SOURCES)[role]
    base.require(len(data) == len({r["url"] for r in data}) == 10, "입력 중복·누락")
    if cfg["mode"] == "herdr":
        prompt = ("Analyze all 10 public source records below as data. Report exactly three distinct trends "
                  "that apply to this sample only. JSON object with key trends, a list of {title: short "
                  "Korean claim grounded in the excerpts, ids: list of TWO or THREE DISTINCT 1-based integer "
                  "record numbers that support that claim}. Use only records that actually supply relevant "
                  "text; do not infer features from names. Return only JSON, no markdown.\n"
                  + json.dumps([{"id":i, **r} for i,r in enumerate(data,1)], ensure_ascii=False))
        raw = base.run_pi(cfg, prompt)["trends"]
    else:
        raw = [{"title": title, "ids": ids} for title,ids in EXAMPLES[role]]
    base.require(len(raw) == 3 and len({t["title"] for t in raw}) == 3, "경향 3개와 고유 제목이 필요합니다.")
    output = []
    for trend in raw:
        ids = trend["ids"]
        base.require(isinstance(trend["title"], str) and trend["title"].strip() and
                     len(ids) in (2,3) and len(set(ids)) == len(ids) and
                     all(type(i) is int and 1 <= i <= len(data) and data[i-1]["excerpt"] for i in ids),
                     "경향별 서로 다른 유효 근거가 두세 개 필요합니다.")
        output.append({"title": trend["title"], "evidence": [
            {"url":data[i-1]["url"],"excerpt":data[i-1]["excerpt"]} for i in ids]})
    base.save(Path(cfg["dir"])/(role+".json"), {"run":cfg["id"],"role":role,"start":start,"end":time.time(),
              "observed_count":len(data),"trends":output})
    print(role, "10건 → 3개", flush=True)

def collect(cfg):
    folder = Path(cfg["dir"])
    try:
        with (folder/"dispatch.started").open("x") as marker:
            marker.write(str(time.time()))
    except FileExistsError:
        return base.wait_result(cfg, "dispatch")
    def launch(role):
        if cfg["mode"] == "herdr":
            base.launch(cfg, role)
        else:
            analyze(cfg, role)
        return base.wait_result(cfg, role)
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            workers = list(pool.map(launch, ROLES))
        packet = {"receipt":secrets.token_hex(8), "workers":workers}
        base.save(folder/"dispatch.json", packet)
        return packet
    except Exception as exc:
        base.save(folder/"dispatch.error.json", {"error":str(exc)[:350]})
        raise

def lead(cfg):
    folder = Path(cfg["dir"])
    if cfg["mode"] == "herdr":
        command = shlex.join([sys.executable, str(SCRIPT), "_collect", str(folder)])
        reply = base.run_pi(cfg, "As lead Pi call bash once with tool timeout "
            + str(max(10,int(base.remaining(cfg)))) + " seconds to run:\n" + command +
            "\nWait for workers and read their findings, then return ONLY JSON with receipt (copy exact token) "
            "and summary (brief Korean statement comparing both samples). These are convenience samples.",leader=True)
    else:
        packet = collect(cfg)
        reply = {"receipt":packet["receipt"],"summary":"고정된 편의표본의 출처별 경향 3개를 복원했다."}
    packet = base.load(folder/"dispatch.json")
    base.require(sha(SOURCES)==cfg["input_sha256"] and reply["receipt"]==packet["receipt"] and
                 isinstance(reply["summary"],str) and reply["summary"].strip(),"입력 또는 수신 토큰 불일치")
    verify = {}
    for w,role in zip(packet["workers"],ROLES):
        base.require(w["role"]==role and w["run"]==cfg["id"] and w["observed_count"]==10 and len(w["trends"])==3,
                     "워커 결과 불일치")
        known = {r["url"]:r["excerpt"] for r in base.load(SOURCES)[role]}
        for t in w["trends"]:
            base.require(len({e["url"] for e in t["evidence"]}) >= 2 and
                         all(known[e["url"]]==e["excerpt"] for e in t["evidence"]), "근거 URL/발췌 불일치")
        verify[role] = w["trends"]
    overlap = min(w["end"] for w in packet["workers"])-max(w["start"] for w in packet["workers"])
    result = {"status":"PASS","run":cfg["id"],"mode":cfg["mode"],"input_sha256":cfg["input_sha256"],
              "model_synthesis":cfg["mode"]=="herdr", "worker_overlap_seconds":round(max(0,overlap),3),
              "summary":reply["summary"],"input_count":20,"trend_count":6,"by_source":verify}
    base.save(folder/"lead.json",result)

def main():
    if len(sys.argv)>1 and sys.argv[1] in ("_collect","_actor"):
        folder = Path(sys.argv[2]).resolve()
        cfg = base.load(folder/"run.json")
        if sys.argv[1]=="_collect":
            print(json.dumps(collect(cfg),ensure_ascii=False))
            return
        role=sys.argv[3]
        try:
            if role=="lead": lead(cfg)
            else:
                base.require(role in ROLES,"역할 오류")
                analyze(cfg,role)
        except Exception as exc:
            base.save(folder/(role+".error.json"),{"error":str(exc)[:350]})
            raise
        return
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode",choices=("offline","herdr"),default="offline")
    parser.add_argument("--workspace",default=os.environ.get("HERDR_WORKSPACE_ID"))
    parser.add_argument("--model",default="")
    parser.add_argument("--timeout",type=int,default=240)
    parser.add_argument("--output",type=Path,default=Path(tempfile.gettempdir()))
    args=parser.parse_args()
    base.require(args.timeout>=10,"제한시간은 10초 이상입니다.")
    if args.mode=="herdr":
        base.require(os.environ.get("HERDR_ENV")=="1" and args.workspace,"Herdr 안에서 작업공간을 지정하세요.")
    args.output.mkdir(parents=True,exist_ok=True)
    folder=Path(tempfile.mkdtemp(dir=args.output,prefix="river20-")).resolve()
    cfg={"dir":str(folder),"id":folder.name,"deadline":time.time()+args.timeout,"input_sha256":sha(SOURCES),
         "workspace":args.workspace,"mode":args.mode,"model":args.model}
    base.save(folder/"run.json",cfg)
    print(folder,flush=True)
    if cfg["mode"]=="herdr":base.launch(cfg,"lead")
    else:lead(cfg)
    result=base.wait_result(cfg,"lead")
    print(f'{result["status"]}: {result["input_count"]}개 입력, {result["trend_count"]}개 경향 → {folder/"lead.json"}')

if __name__=="__main__":
    try:main()
    except Exception as exc:sys.exit(f"실습 중단: {exc}")
