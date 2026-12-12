#!/usr/bin/env python3
"""FoxNotes의 두 문서 위임을 임시 Git 저장소에서 실행한다."""
import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import secrets
import shlex
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
SCRIPT = Path(__file__).resolve()
sys.path.insert(0, str(SCRIPT.parents[1]))
import run as base

INPUT = SCRIPT.with_name("input.json")
ROLES = ("faq", "troubleshooting")

def git(path, *args):
    return subprocess.run(["git", "-C", str(path), *args], check=True, text=True,
                          capture_output=True, timeout=20).stdout.strip()

def launch(cfg, role):
    folder = Path(cfg["dir"])
    work = folder / ("repo" if role == "lead" else role)
    tab = base.invoke_herdr("tab", "create", "--workspace", cfg["workspace"], "--cwd", str(work),
                            "--label", f'{cfg["id"]}-{role}', "--no-focus")
    pane = tab["root_pane"]["pane_id"]
    base.save(folder/f"tab-{role}.json", {"tab":tab["tab"]["tab_id"],"pane":pane})
    command = shlex.join([sys.executable,str(SCRIPT),"_actor",str(folder),role])
    base.invoke_herdr("pane","run",pane,command)
    print(f"{role} → {pane}", flush=True)

def validate(cfg, role):
    work = Path(cfg["dir"])/role
    target = "docs/"+role+".md"
    sha = git(work,"rev-parse","HEAD")
    base.require(git(work,"branch","--show-current")=="feat/"+role, "브랜치 불일치")
    base.require(git(work,"rev-parse","HEAD^")==cfg["initial"], "기준 커밋 불일치")
    base.require(git(work,"diff","--name-only",cfg["initial"],sha).splitlines()==[target], "다른 경로가 변경됐습니다.")
    base.require(not git(work,"status","--porcelain"),"커밋 후 남은 변경 발견")
    text = git(work,"show",sha+":"+target)
    facts = base.load(INPUT)["facts"]
    base.require(sum(line.startswith("## ") for line in text.splitlines())==6, "항목 수 불일치")
    base.require(all(text.count("["+f["id"]+"]")==1 for f in facts), "제품 명세 근거 누락")
    return {"role":role,"branch":"feat/"+role,"commit":sha,"changed_files":[target],
            "sections":6,"source_ids":[f["id"] for f in facts],"content":text}

def write_doc(cfg, role):
    start = time.time()
    work = Path(cfg["dir"])/role
    facts = base.load(work/"product.json")["facts"]
    task = "FAQ question and answer" if role=="faq" else "problem symptom and actionable remedy"
    prompt = ("You are the assigned document author in an independent git worktree. Write Korean FoxNotes "
              +task+" entries. Return ONLY a JSON object with key entries. It must contain exactly six "
              "objects in F1..F6 order. Each object must have id, heading, body. Use one supplied fact per "
              "entry, include no unsupported features. Heading and body must each be plain text on a single line.\n"
              +json.dumps(facts,ensure_ascii=False))
    result=base.run_pi(dict(cfg, dir=str(work)),prompt)
    entries=result["entries"]
    base.require([e["id"] for e in entries]==[f["id"] for f in facts], "근거 순서·수 불일치")
    title="FAQ" if role=="faq" else "문제 해결"
    lines=["# FoxNotes "+title,""]
    for row in entries:
        for key in ("heading","body"):
            base.require(isinstance(row[key],str) and row[key].strip() and len(row[key].splitlines())==1,
                         "문서 항목 형식 불일치")
        lines.extend(["## "+row["heading"],"",row["body"],"",f'근거 [{row["id"]}]',""])
    path = work/"docs"/(role+".md")
    path.parent.mkdir(exist_ok=True)
    with path.open("x",encoding="utf8") as f:
        f.write("\n".join(lines))
    git(work,"add","--",str(path.relative_to(work)))
    git(work,"-c","commit.gpgsign=false","commit","-m","docs: FoxNotes "+title)
    report=validate(cfg,role)
    report.update(start=start,end=time.time())
    base.save(Path(cfg["dir"])/(role+".json"),report)
    print(role,report["commit"],flush=True)

def collect(cfg):
    folder=Path(cfg["dir"])
    try:
        with (folder/"dispatch.started").open("x") as f:
            f.write(str(time.time()))
    except FileExistsError:
        return base.wait_result(cfg,"dispatch")
    def worker(role):
        launch(cfg,role)
        return base.wait_result(cfg,role)
    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            reports=list(pool.map(worker,ROLES))
        packet={"receipt":secrets.token_hex(8),"reports":reports}
        base.save(folder/"dispatch.json",packet)
        return packet
    except Exception as exc:
        base.save(folder/"dispatch.error.json",{"error":str(exc)[:350]})
        raise

def lead(cfg):
    folder=Path(cfg["dir"])
    cmd=shlex.join([sys.executable,str(SCRIPT),"_collect",str(folder)])
    received=base.run_pi(dict(cfg, dir=str(folder/"repo")), "You are the lead Pi. Use bash exactly once with tool timeout "
            +str(int(base.remaining(cfg)))+" seconds to delegate FoxNotes FAQ and troubleshooting to parallel "
            "worker worktrees via this controller command:\n"+cmd+
            "\nWait for both workers. Return only JSON with receipt (exact token from output) and summary "
            "(one short Korean sentence referring to the results).",leader=True)
    packet=base.load(folder/"dispatch.json")
    base.require(received["receipt"]==packet["receipt"] and received.get("summary"),"메인 Pi 회신 검증 실패")
    reports=[validate(cfg,r) for r in ROLES]
    base.require(git(folder/"repo","rev-parse","HEAD")==cfg["initial"],"main 변경 감지")
    base.require(not git(folder/"repo","status","--porcelain"),"기본 체크아웃 변경 감지")
    base.require(reports[0]["commit"]!=reports[1]["commit"],"커밋 구분 실패")
    times=packet["reports"]
    overlap=min(r["end"] for r in times)-max(r["start"] for r in times)
    result={"run":cfg["id"],"status":"PASS","initial":cfg["initial"],"role_topology":"Pi lead → two Pi document workers",
            "implementation":"native Herdr tabs, native Pi; Python creates worktrees, renders Pi-authored sections, commits and verifies Git",
            "herdsman_extension_used":False,"original_additional_agent_tier_reproduced":False,
            "summary":received["summary"],"worker_overlap_seconds":round(max(0,overlap),3),"reports":reports,
            "tabs":{r:base.load(folder/("tab-"+r+".json")) for r in ("lead",*ROLES)}}
    base.save(folder/"lead.json",result)

def main():
    if len(sys.argv)>1 and sys.argv[1] in ("_collect","_actor"):
        folder=Path(sys.argv[2]).resolve()
        cfg=base.load(folder/"run.json")
        if sys.argv[1]=="_collect":
            print(json.dumps(collect(cfg),ensure_ascii=False))
            return
        role=sys.argv[3]
        try:
            if role=="lead": lead(cfg)
            else:
                base.require(role in ROLES,"역할 오류")
                write_doc(cfg,role)
        except Exception as exc:
            base.save(folder/(role+".error.json"),{"error":str(exc)[:350]})
            raise
        return
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace",default=os.environ.get("HERDR_WORKSPACE_ID"))
    parser.add_argument("--model",default="")
    parser.add_argument("--timeout",type=int,default=240)
    args=parser.parse_args()
    base.require(os.environ.get("HERDR_ENV")=="1" and args.workspace,"Herdr 안에서 작업공간을 지정하세요.")
    base.require(args.timeout>=10,"제한시간은 10초 이상입니다.")
    folder=Path(tempfile.mkdtemp(prefix="foxnotes-")).resolve()
    repo=folder/"repo"
    repo.mkdir()
    git(repo,"init","-b","main")
    git(repo,"config","user.name","FoxNotes Demo")
    git(repo,"config","user.email","foxnotes@example.invalid")
    (repo/"product.json").write_bytes(INPUT.read_bytes())
    git(repo,"add","--","product.json")
    git(repo,"-c","commit.gpgsign=false","commit","-m","feat: FoxNotes 교육용 명세")
    cfg={"id":folder.name,"dir":str(folder),"initial":git(repo,"rev-parse","HEAD"),
         "model":args.model,"workspace":args.workspace,"deadline":time.time()+args.timeout}
    for role in ROLES:
        git(repo,"worktree","add","-b","feat/"+role,str(folder/role),"main")
    base.save(folder/"run.json",cfg)
    print(folder,flush=True)
    launch(cfg,"lead")
    result=base.wait_result(cfg,"lead")
    print(f'{result["status"]} → {folder/"lead.json"}')

if __name__=="__main__":
    try:main()
    except Exception as exc:sys.exit(f"실습 중단: {exc}")
