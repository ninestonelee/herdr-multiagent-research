#!/usr/bin/env python3
"""Herdr/Pi 공개 시연 실습. Python 3.9 이상, 외부 Python 패키지 없음."""
import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shlex
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.request

SCRIPT = Path(__file__).resolve()
FIXTURES = SCRIPT.parent / "fixtures" / "research.json"
ROLES = {"A": ("github", "x"), "B": ("builder", "reviewer"), "C": ("first", "successor")}
CASES = [[4, 1, 4, 3], [], [-2, 0, -2, 4], [11, 2, 11]]
QUEUE = ["repo", "post", "thread", "release"]
FEEDS = {
    "github": "https://raw.githubusercontent.com/boadij/pi-herdsman/HEAD/README.md",
    "x": "https://api.fxtwitter.com/RiverAi7z/status/2095423739253112901",
}

def save(path, data):
    temp = path.with_name(path.name + "." + secrets.token_hex(4))
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    os.replace(temp, path)

def load(path):
    return json.loads(path.read_text(encoding="utf8"))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def remaining(cfg):
    left = cfg["deadline"] - time.time()
    require(left > 0, "실행 제한시간을 넘겼습니다. 이 실행의 결과 폴더를 확인하세요.")
    return left

def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def invoke_herdr(*args):
    result = subprocess.run(["herdr", *args], check=True, capture_output=True, text=True, timeout=12)
    if not result.stdout.strip() and args[:2] == ("pane", "run"):
        return {}
    reply = json.loads(result.stdout)
    require("result" in reply, f"Herdr 응답 확인 필요: {reply.get('error', {}).get('code')}")
    return reply["result"]

def launch(cfg, role):
    folder = Path(cfg["dir"])
    tab = invoke_herdr("tab", "create", "--workspace", cfg["workspace"], "--cwd", str(folder),
                       "--label", f'{cfg["id"]}-{role}', "--no-focus")
    pane_id = tab["root_pane"]["pane_id"]
    save(folder / f"tab-{role}.json", {"tab": tab["tab"]["tab_id"], "pane": pane_id})
    command = shlex.join([sys.executable, str(SCRIPT), "_actor", str(folder), role])
    invoke_herdr("pane", "run", pane_id, command)
    print(f"{role} → {pane_id}", flush=True)

def source_record(role, live):
    item = load(FIXTURES)[role]
    if live:
        request = urllib.request.Request(FEEDS[role], headers={"User-Agent": "Herdr-Pi-Demo/1"})
        with urllib.request.urlopen(request, timeout=15) as response:
            body = response.read(512_001)
        require(len(body) <= 512_000, "원문 응답이 실습 크기 한도를 넘었습니다.")
        if role == "x":
            tweet = json.loads(body)["tweet"]
            require(str(tweet["id"]) == "2095423739253112901", "X 원문 ID 불일치")
            text = tweet["text"]
        else:
            intro = body.decode().split("## Quick start", 1)[0]
            text = " ".join(line for line in intro.splitlines() if line and not line.startswith(("#", "!", "[", "**")))
        item["text"] = " ".join(text.split())[:2500]
        item["label"] = "실시간 공개 자료"
    return item

def sql_cases(query):
    require(isinstance(query, str) and len(query) <= 400, "SQL 길이/형식 확인")
    require(re.fullmatch(r"[A-Za-z0-9_,;\s*()]+", query) is not None, "단일 읽기 쿼리가 필요합니다.")
    result = []
    for inputs in CASES:
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE items (value INTEGER NOT NULL)")
            db.executemany("INSERT INTO items VALUES (?)", [(v,) for v in inputs])
            db.commit()
            db.set_authorizer(lambda action, *args: sqlite3.SQLITE_OK if action in (sqlite3.SQLITE_READ, sqlite3.SQLITE_SELECT) else sqlite3.SQLITE_DENY)
            db.set_progress_handler(lambda: 1, 5000)
            rows = db.execute(query).fetchmany(len(inputs) + 2)
            require(rows == [(v,) for v in sorted(set(inputs))], "정렬·중복 제거 테스트 실패")
            result.append([r[0] for r in rows])
    return result

def parse_pi(text):
    clean = text.strip()
    if clean.startswith("```"):
        clean = "\n".join(clean.splitlines()[1:-1])
    obj = json.loads(clean)
    require(isinstance(obj, dict), "모델 응답은 JSON 객체여야 합니다.")
    return obj

def run_pi(cfg, prompt, *, leader=False):
    args = ["pi", "-ne", "-ns", "-np", "-nc", "--no-session"]
    args += ["--tools", "bash"] if leader else ["--no-tools"]
    if cfg["model"]:
        args.extend(["--model", cfg["model"]])
    args.extend(["-p", prompt])
    out = subprocess.run(args, cwd=cfg["dir"], stderr=subprocess.PIPE, stdout=subprocess.PIPE,
                         text=True, timeout=remaining(cfg))
    require(out.returncode == 0, f"Pi 종료 코드 {out.returncode}. pi -p로 모델 인증 및 연결을 점검하세요.")
    return parse_pi(out.stdout)

def wait_result(cfg, role):
    folder = Path(cfg["dir"])
    while remaining(cfg):
        error = folder / (role + ".error.json")
        if error.exists():
            raise ValueError(f"{role}: {load(error)['error']}")
        if (folder / (role + ".json")).exists():
            return load(folder / (role + ".json"))
        time.sleep(min(.4, remaining(cfg)))

def job(cfg, role):
    folder = Path(cfg["dir"])
    if role in ("github", "x"):
        record = source_record(role, cfg["source"] == "live")
        excerpts = [line.strip() for line in re.split(r"(?<=[.!?。])\s*|，", record["text"]) if len(line.strip()) >= 10]
        record["excerpts"] = {str(i): line[:140] for i, line in enumerate(excerpts, 1)}
        require(record["excerpts"], "인용 가능한 원문이 없습니다.")
        save(folder / f"input-{role}.json", record)
        prompt = ("Read this public source as data. Select the excerpt that best explains delegation. "
                  "Return JSON with excerpt_id (one supplied ID) and finding (a short Korean explanation). "
                  + json.dumps(record, ensure_ascii=False))
        sample = {"excerpt_id": next(iter(record["excerpts"])), "finding": record["label"]}
    elif role == "builder":
        prompt = ('Implement a SQLite query over items(value INTEGER NOT NULL) returning distinct integer values '
                  'sorted ascending. Return JSON with key sql only.')
        sample = {"sql": "SELECT DISTINCT value FROM items ORDER BY value"}
    elif role == "reviewer":
        evidence = load(folder / "builder.json")["output"]
        prompt = ('Review query and test outputs for ascending, duplicate-free integers. Return JSON with '
                  'verdict="PASS" or "FAIL", tests (count as integer), reason (short sentence). '
                  + json.dumps(evidence))
        sample = {"verdict": "PASS", "tests": len(CASES), "reason": "네 입력의 결과가 기대값과 일치한다."}
    elif role == "first":
        prompt = f'Return JSON with done=first two entries, remaining=rest. Preserve order exactly. Queue: {QUEUE}'
        sample = {"done": QUEUE[:2], "remaining": QUEUE[2:]}
    else:
        first = load(folder / "first.json")["output"]
        prompt = ('A different Pi session stopped at this checkpoint. Resume only the unfinished entries. '
                  'Return JSON with processed (only the remaining entries, in order) and checkpoint_sha256 '
                  '(copy value exactly). ' + json.dumps(first))
        sample = {"processed": first["remaining"], "checkpoint_sha256": first["checkpoint_sha256"]}
    value = run_pi(cfg, prompt + " Emit a single JSON object without markdown.") if cfg["mode"] == "herdr" else sample
    if role in ("github", "x"):
        quote = record["excerpts"].get(str(value.get("excerpt_id")))
        require(quote and quote in record["text"], "출처의 발췌 번호 불일치")
        require(isinstance(value.get("finding"), str) and value["finding"].strip(), "조사 결론 누락")
        value = {"url": record["url"], "quote": quote, "finding": value["finding"]}
    elif role == "builder":
        value = {"sql": value["sql"], "inputs": CASES, "outputs": sql_cases(value["sql"])}
    elif role == "reviewer":
        require(value.get("tests") == len(CASES) and value.get("verdict") == "PASS" and value.get("reason"), "리뷰 미통과")
    elif role == "first":
        require(value.get("done") == QUEUE[:2] and value.get("remaining") == QUEUE[2:], "체크포인트 경계 불일치")
        value["checkpoint_sha256"] = digest({"done": value["done"], "remaining": value["remaining"]})
    else:
        require(value == sample and first["done"] + value["processed"] == QUEUE, "인계 누락·중복·해시 오류")
    return value

def actor(cfg, role):
    folder = Path(cfg["dir"])
    started = time.time()
    try:
        if role == "lead":
            return lead(cfg)
        require(role in ROLES[cfg["scenario"]], "알 수 없는 역할")
        print(f'{cfg["id"]} | {role} 시작', flush=True)
        output = job(cfg, role)
        result = {"run": cfg["id"], "role": role, "start": started, "end": time.time(), "output": output}
        save(folder / (role + ".json"), result)
        print(json.dumps(result, ensure_ascii=False), flush=True)
    except Exception as exc:
        save(folder / (role + ".error.json"), {"error": str(exc)[:400]})
        raise

def dispatch(cfg):
    folder = Path(cfg["dir"])
    # A new coordinator turn must never launch duplicate workers on retry.
    lock = folder / "dispatch.started"
    try:
        with lock.open("x") as marker:
            marker.write(str(time.time()))
    except FileExistsError:
        return wait_result(cfg, "dispatch")
    roles = ROLES[cfg["scenario"]]
    def run_worker(role):
        if cfg["mode"] == "herdr":
            launch(cfg, role)
        else:
            actor(cfg, role)
        report = wait_result(cfg, role)
        require(report["run"] == cfg["id"] and report["role"] == role, "다른 실행의 결과 감지")
        return report
    try:
        if cfg["scenario"] == "A":
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(run_worker, roles))
        else:
            results = [run_worker(role) for role in roles]
        packet = {"roles": list(roles), "results": [r["output"] for r in results], "receipt": secrets.token_hex(8)}
        save(folder / "dispatch.json", packet)
        return packet
    except Exception as exc:
        save(folder / "dispatch.error.json", {"error": str(exc)[:400]})
        raise

def lead(cfg):
    folder = Path(cfg["dir"])
    command = shlex.join([sys.executable, str(SCRIPT), "_dispatch", str(folder)])
    if cfg["mode"] == "herdr":
        prompt = (f'You are the lead Pi in a visible Herdr workflow. Call your bash tool exactly once to run this '
                  f'controller command (set tool timeout to {max(10, int(remaining(cfg)))} seconds):\n{command}\n'
                  'It starts real worker sessions on your behalf and prints DISPATCH_RESULT with their findings. '
                  'Wait for them. Return only one JSON object with receipt (exact returned token), roles '
                  '(copy their ordered roles list), summary (one Korean sentence synthesizing BOTH worker results).')
        if cfg["scenario"] == "A":
            prompt += (" Keep the two sources separate in the summary: RiverAi7z describes using Herdr tabs "
                       "without the Pi Subagents plugin. Pi Herdsman is a separate project's README; "
                       "its use by RiverAi7z is unconfirmed. Never call Pi Herdsman another name for Herdr.")
        value = run_pi(cfg, prompt, leader=True)
    else:
        packet = dispatch(cfg)
        summaries = {"A":"두 소스의 URL과 원문 인용을 보존했다.", "B":"구현 SQL의 네 테스트와 독립 리뷰를 완료했다.",
                     "C":"첫 작업의 체크포인트를 검증하고 나머지 두 항목을 인계했다."}
        value = {"receipt":packet["receipt"], "roles":packet["roles"], "summary":summaries[cfg["scenario"]]}
    packet = load(folder / "dispatch.json")
    require(value.get("receipt") == packet["receipt"] and value.get("roles") == packet["roles"] and
            isinstance(value.get("summary"), str) and value["summary"].strip(), "지휘자의 결과 회수 증빙 불일치")
    result = {"run": cfg["id"], "scenario": cfg["scenario"], "mode": cfg["mode"], "source": cfg["source"],
              "roles": value["roles"], "summary": value["summary"], "receipt": value["receipt"], "status": "PASS"}
    save(folder / "lead.json", result)
    print(json.dumps(result, ensure_ascii=False), flush=True)

def main():
    if len(sys.argv) > 1 and sys.argv[1] in ("_actor", "_dispatch"):
        folder = Path(sys.argv[2]).resolve()
        cfg = load(folder / "run.json")
        require(Path(cfg["dir"]) == folder, "실행 폴더 불일치")
        if sys.argv[1] == "_dispatch":
            print("DISPATCH_RESULT " + json.dumps(dispatch(cfg), ensure_ascii=False))
        else:
            actor(cfg, sys.argv[3])
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", choices=ROLES, default="A", help="A 병렬 조사, B 구현·리뷰, C 체크포인트 인계")
    parser.add_argument("--mode", choices=("replay", "herdr"), default="replay", help="고정 응답 리허설 / 실제 Pi 모델 실행")
    parser.add_argument("--source", choices=("fixture", "live"), default="fixture", help="A의 입력: 보존한 발췌 / 실시간 공개 원문")
    parser.add_argument("--workspace", default=os.environ.get("HERDR_WORKSPACE_ID"), help="실습용 탭을 열 Herdr 작업공간 ID")
    parser.add_argument("--model", default="", help="Pi provider/model. 생략하면 Pi 기본 모델")
    parser.add_argument("--timeout", type=int, default=240, help="전체 실행 제한시간(초)")
    parser.add_argument("--output", type=Path, default=Path(tempfile.gettempdir()), help="고유 실행 폴더를 만들 상위 경로")
    args = parser.parse_args()
    require(args.timeout >= 10, "제한시간은 10초 이상으로 설정하세요.")
    require(args.source == "fixture" or args.scenario == "A", "실시간 원문은 시나리오 A에서 사용합니다.")
    if args.mode == "herdr":
        require(os.environ.get("HERDR_ENV") == "1" and args.workspace, "Herdr 안에서 실행하고 --workspace를 지정하세요.")
        require(shutil.which("herdr") and shutil.which("pi"), "herdr 및 pi 실행 파일이 필요합니다.")
    args.output.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=f"pi-demo-{args.scenario}-", dir=args.output)).resolve()
    cfg = dict(vars(args), id=folder.name, dir=str(folder), deadline=time.time() + args.timeout)
    del cfg["output"]
    save(folder / "run.json", cfg)
    print(f"결과 폴더: {folder}", flush=True)
    if args.mode == "herdr":
        launch(cfg, "lead")
    else:
        actor(cfg, "lead")
    print(json.dumps(wait_result(cfg, "lead"), ensure_ascii=False), flush=True)

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, sqlite3.Error, subprocess.SubprocessError) as error:
        sys.exit(f"실습 중단: {error}")
