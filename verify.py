"""Validate the recorded outputs of a completed demo, independently of pane status."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from run import CASES, QUEUE, ROLES, sql_cases


def require(value, message):
    if not value:
        raise ValueError(message)


def verify(folder):
    def load(name):
        return json.loads((folder / (name + ".json")).read_text())

    run, lead, dispatch = load("run"), load("lead"), load("dispatch")
    scenario, mode, run_id = run["scenario"], run["mode"], run["id"]
    roles = list(ROLES[scenario])
    workers = [load(role) for role in roles]
    require(lead["run"] == run_id and lead["status"] == "PASS" and lead["mode"] == mode and
            lead["scenario"] == scenario and lead["source"] == run["source"], "실행 정보 불일치")
    require(lead["receipt"] == dispatch["receipt"] and lead["summary"] and
            roles == lead["roles"] == dispatch["roles"], "결과 수신 기록 불일치")
    for role, worker, result in zip(roles, workers, dispatch["results"]):
        require((worker["run"], worker["role"]) == (run_id, role) and worker["end"] >= worker["start"]
                and worker["output"] == result, "워커 기록 불일치")
    require(len(dispatch["results"]) == len(roles), "결과 개수 불일치")
    evidence = {"scenario": scenario, "mode": mode, "source": run["source"], "run": run_id,
                "summary": lead["summary"], "workers": workers}
    first, last = workers
    if mode == "herdr":
        tabs = {role: load("tab-" + role) for role in ["lead", *roles]}
        for field in ("tab", "pane"):
            require(len({item[field] for item in tabs.values()}) == 3, "서로 다른 세 개의 탭과 페인 필요")
        evidence["herdr"] = tabs
    if scenario == "A":
        for role, worker in zip(roles, workers):
            source = load("input-" + role)
            out = worker["output"]
            require(out["url"] == source["url"] and 10 <= len(out["quote"]) <= 140
                    and out["quote"] in source["text"] and out["finding"].strip(), "인용 대조 실패")
        if mode == "herdr":
            overlap = min(w["end"] for w in workers) - max(w["start"] for w in workers)
            require(overlap > 0, "워커 실행 시간이 겹치지 않음")
            evidence["overlap_seconds"] = round(overlap, 3)
    elif scenario == "B":
        builder, review = first["output"], last["output"]
        require(last["start"] >= first["end"] and builder["inputs"] == CASES and
                sql_cases(builder["sql"]) == builder["outputs"] and review["tests"] == len(CASES)
                and review["verdict"] == "PASS", "SQL 재실행 또는 독립 리뷰 불일치")
    else:
        checkpoint, resumed = first["output"], last["output"]
        data = {k: checkpoint[k] for k in ("done", "remaining")}
        encoded = json.dumps(data, sort_keys=True, ensure_ascii=False).encode()
        require(last["start"] >= first["end"] and hashlib.sha256(encoded).hexdigest() ==
                checkpoint["checkpoint_sha256"] == resumed["checkpoint_sha256"] and
                checkpoint["done"] == QUEUE[:2] and checkpoint["remaining"] == resumed["processed"] ==
                QUEUE[2:], "체크포인트 또는 처리 순서 불일치")
    return evidence


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps([verify(path) for path in args.folders], ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        sys.exit(f"검증 실패: {exc}")
