"""Run one condition (A, B or C) over data/eval_set.csv and save predictions.

usage:
  python src/run.py --method A --backend llamacpp --model models/qwen2.5-3b-instruct-q4_k_m.gguf
  python src/run.py --method C --backend openai --model gpt-4o-mini
"""
import argparse, csv, json, os, re, time
from datetime import datetime, timezone

import prompts, rules
from llm import LLM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_csv(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parse_json(text):
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        return {}


def to_int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", choices=["A", "B", "C"], required=True)
    ap.add_argument("--backend", default="llamacpp")
    ap.add_argument("--model", required=True)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    rows = load_csv("eval_set.csv")
    if args.limit:
        rows = rows[: args.limit]
    rec = {r["ingredient"]: r["recognized_function"] for r in load_csv("recognized_functions.csv")}
    llm = LLM(args.backend, args.model)
    build = {"A": prompts.prompt_A, "B": prompts.prompt_B, "C": prompts.prompt_C}[args.method]

    out = []
    for r in rows:
        system, user = build(r, rec)
        t0 = time.time()
        schema = prompts.SCHEMA_CLASSIFY if args.method == "C" else prompts.SCHEMA_JUDGE
        raw = llm.chat(system, user, schema=schema)
        d = parse_json(raw)
        if args.method == "C":
            claim = d.get("claim", "없음")
            verdict, ho = rules.judge(r["food_type"], claim, d.get("matches_recognized"))
            extra = {"claim": claim, "matches_recognized": d.get("matches_recognized")}
        else:
            verdict = d.get("verdict") if d.get("verdict") in ("위반", "정상") else "파싱실패"
            ho = to_int(d.get("ho")) if verdict == "위반" else None
            extra = {}
        out.append({"id": r["id"], "gold": r["gold"], "gold_ho": r["gold_ho"],
                    "difficulty": r["difficulty"], "pred": verdict, "pred_ho": ho,
                    "sec": round(time.time() - t0, 2), "raw": raw, **extra})
        print(r["id"], r["gold"], "->", verdict, ho, flush=True)

    tag = re.sub(r"[^A-Za-z0-9.\-]", "_", llm.name)
    path = os.path.join(ROOT, "results", f"pred_{args.method}_{tag}.json")
    meta = {"method": args.method, "model": llm.name,
            "run_at": datetime.now(timezone.utc).isoformat(), "n": len(out)}
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"meta": meta, "predictions": out}, f, ensure_ascii=False, indent=1)
    print("saved", path)


if __name__ == "__main__":
    main()
