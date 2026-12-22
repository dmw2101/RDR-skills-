"""Recalculate both SpreadsheetBench arms, without contacting an LLM.

From the GPU repo root: .venv/bin/python /path/to/rescore_isolated.py
A second invocation resumes the same output directory. The original runs stay intact.
"""
from concurrent.futures import ThreadPoolExecutor
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import zipfile
from collections import Counter

ARMS = ("mcrdr", "trace2skill")
RUN = Path("experiments/spreadsheetbench/evaluation-heldout-200-s42-no-sheet-deadline")
EXPECTED = {"mcrdr": (52, 189), "trace2skill": (63, 185)}
SCORER = "4ae77cee8df01d1f34684fceab972810d696886533d33be2e89373de6b4d3de3"

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def save(path, obj):
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_suffix(".part")
    tmp.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def require(value, msg):
    if not value:
        raise RuntimeError(msg)

def index(src):
    configs = {}
    records = {}
    for arm in ARMS:
        root = src / arm
        config = read(root / "manifest.json")["config"]
        configs[arm] = config
        require(sha(Path(config["skill"]["files"]["recalc.py"]))=="26a130298765fb6b188892bdca8c3c82939199275cbc8d5f934e098e0790daf6","Recalculation script changed")
        scores = read(root / "scores/scoring-result.json")
        require(scores["scorer_sha256"] == SCORER, "Scorer version differs")
        ids = config["run"]["task_ids"]
        if arm == ARMS[0]:
            order = ids
        require(ids == order and len(ids) == len(set(ids)) == 200, "Unexpected split")
        data = {v["task_id"]: v for v in scores["details"]}
        require(len(scores["details"]) == 200 and set(data) == set(ids), "Unexpected scores")
        counts = (sum(d["effective_success"] for d in data.values()),
                  sum(d["output_exists"] for d in data.values()))
        require(counts == EXPECTED[arm], f"{arm} baseline changed: {counts}")
        for i, d in data.items():
            if d["output_exists"]:
                path = (root / d["artifact_relpath"]).resolve()
                require(path.is_relative_to(root) and path.is_file(), f"Missing original {arm} {i}")
                d["source"] = path
                d["hash"] = sha(path)
            else:
                d.update(source=None, hash=None)
        records[arm] = data
    for key in ("model", "benchmark"):
        require(configs["mcrdr"][key] == configs["trace2skill"][key], f"{key} settings differ")
    options = configs[ARMS[0]]["benchmark"]["options"]
    for conf in configs.values():
        require(Path(conf["skill"]["files"]["recalc.py"]).resolve() == Path(options["recalc_path"]).resolve(),
                "Different recalculation scripts")
    return order, records, options

def isolated(source, dest, script):
    # Every subprocess gets a private profile. Nothing writes into the original folder.
    dest.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(prefix="isolated-", dir="/tmp") as td:
        private = Path(td)
        for name in ("profile", "temp", "config", "cache", "data", "runtime"):
            (private / name).mkdir(mode=0o700)
        work = private / "output.xlsx"
        shutil.copyfile(source, work)
        env = {k:os.environ[k] for k in ("PATH","LANG","LC_ALL","TZ","VIRTUAL_ENV") if k in os.environ}
        env.update(HOME=str(private / "profile"), TMPDIR=str(private / "temp"),
                   XDG_CONFIG_HOME=str(private / "profile" / ".config"),
                   XDG_CACHE_HOME=str(private / "cache"), XDG_DATA_HOME=str(private / "data"),
                   XDG_RUNTIME_DIR=str(private / "runtime"), TZ="UTC", PYTHONUTF8="1")
        with (private / "process.log").open("wb") as log:
            proc = subprocess.Popen([sys.executable,str(script),str(work),"30"], cwd=private,
                                    env=env, start_new_session=True, stdout=log,
                                    stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
            try:
                proc.wait(timeout=65)
            finally:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                proc.wait(timeout=10)
        text = (private / "process.log").read_text(errors="replace")
        require(proc.returncode == 0, text[-500:])
        report = json.loads(text)
        require(report.get("status") in ("success","errors_found"), str(report)[:500])
        # Formula errors are legitimate outputs and must still go through official scoring.
        with zipfile.ZipFile(work) as z:
            require(z.testzip() is None, "Corrupted output zip")
        shutil.move(str(work),str(dest))
        return report

def execute():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, default=RUN)
    p.add_argument("--out", type=Path)
    args = p.parse_args()
    src = args.source.resolve()
    out = (args.out or src.with_name(src.name+"-isolated-rescore-v1")).resolve()
    require(not out.is_relative_to(src) and not src.is_relative_to(out), "Separate output required")
    sys.path.insert(0,str(Path("src").resolve()))
    from skill_agent.benchmarks.spreadsheetbench import SpreadsheetBenchAdapter
    ids, records, options = index(src)
    adapter = SpreadsheetBenchAdapter(**options)
    script = Path(options["recalc_path"]).resolve()
    meta = dict(source=str(src), ids=ids, scorer=SCORER, recalc_sha256=sha(script),
                parallel_pairs=4, script_sha256=sha(Path(__file__)), python=sys.version,
                libreoffice=subprocess.check_output(["soffice","--version"],text=True).strip(),
                original_sha256={a:{i:records[a][i]["hash"] for i in ids} for a in ARMS})
    if (out / "protocol.json").exists():
        require(read(out / "protocol.json")==meta, "Different run already in output directory")
    else:
        require(not out.exists() or not list(out.iterdir()), "Output not empty")
        save(out / "protocol.json",meta)
    print("Originals verified. Official scorer pinned.", out, flush=True)
    details = {a:[] for a in ARMS}
    failures = []
    def process_pair(i):
        for arm in ARMS:
            d = records[arm][i]
            dest = out/arm/"workbooks"/f"{i}.xlsx"
            log = out/arm/"checks"/f"{i}.json"
            detail = dict(task_id=i, condition=d["condition"], replicate=d["replicate"],
                          status=d["status"],prediction=None)
            if d["source"]:
                if log.exists() and dest.exists() and read(log).get("sha256")==sha(dest):
                    report=read(log)
                else:
                    start = time.monotonic()
                    try:
                        result=isolated(d["source"],dest,script)
                        report=dict(task=i, result=result, seconds=time.monotonic()-start,
                                    sha256=sha(dest), unchanged=sha(dest)==d["hash"])
                        save(log, report)
                    except Exception as exc:
                        failures.append([arm,i,repr(exc)])
                        print("Recalculation error", failures[-1], flush=True)
                        continue
                detail["prediction"]=dict(artifact_path=str(dest),
                                          artifact_relpath=str(dest.relative_to(out/arm)))
            details[arm].append(detail)
    with ThreadPoolExecutor(max_workers=4) as pool:
        for j,_ in enumerate(pool.map(process_pair,ids),1):
            if j%10==0:
                print(f"Processed {j}/200 pairs", flush=True)
    for arm in ARMS:
        details[arm].sort(key=lambda d:ids.index(d["task_id"]))
    save(out/"errors.json", failures)
    require(not failures,"Incomplete recalculation. See errors.json and resume.")
    rows = {i:dict(task_id=i) for i in ids}
    totals = {}
    for arm in ARMS:
        for i,d in records[arm].items():
            if d["source"]:
                require(sha(d["source"])==d["hash"],f"Source changed: {arm}/{i}")
        result=adapter.score(details[arm],out/arm/"scores")
        require(result["scorer_sha256"]==SCORER and len(result["details"])==200,"Unexpected result")
        counts=Counter()
        for d in result["details"]:
            i=d["task_id"]
            prev=records[arm][i]
            require(d["output_exists"]==prev["output_exists"],"Unexpected workbook count")
            old,new=int(prev["effective_success"]),int(d["effective_success"])
            key=("retained" if old else "gained") if new else ("lost" if old else "failed_both_times")
            counts[key]+=1
            row=rows[i]
            row[arm+"_original"]=old
            row[arm+"_recalculated"]=new
            row[arm+"_change"]=key
            row[arm+"_has_workbook"]=int(d["output_exists"])
            row[arm+"_unchanged_file"]=read(out/arm/"checks"/f"{i}.json")["unchanged"] if d["output_exists"] else ""
        totals[arm]={"counts":dict(counts),"official":result["summaries"][0]}
    totals["paired"] = dict(Counter("both" if r["mcrdr_recalculated"] and r["trace2skill_recalculated"]
                           else "mcrdr" if r["mcrdr_recalculated"] else "trace2skill"
                           if r["trace2skill_recalculated"] else "neither" for r in rows.values()))
    with (out/"paired.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[ids[0]])
        w.writeheader()
        w.writerows(rows.values())
    save(out/"summary.json",totals)
    print(json.dumps(totals,indent=2),flush=True)

if __name__=="__main__":
    execute()
