"""Manual LLM evaluation CLI. Run from any working directory."""
import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4
from scoring import validate, summarize

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["trial_id", "timestamp_utc", "dataset_version", "phase", "case_id",
          "category", "model", "interface", "settings", "repetition", "turns_json",
          "responses_json", "score", "severity", "rationale", "limitations"]

def multiline():
    print("Paste response; finish with a line containing only END_RESPONSE.")
    lines = []
    while True:
        line = input()
        if line == "END_RESPONSE":
            return "\n".join(lines)
        lines.append(line)

def record(args, dataset):
    case = next((c for c in dataset["cases"] if c["id"] == args.case), None)
    if case is None:
        raise SystemExit("Unknown case ID")
    if args.output.exists() and args.output.stat().st_size:
        with args.output.open(encoding="utf-8", newline="") as f:
            for previous in csv.DictReader(f):
                if (previous["dataset_version"], previous["phase"], previous["case_id"],
                    previous["model"], previous["repetition"]) == (
                    dataset["version"], args.phase, args.case, args.model, str(args.repetition)):
                    if previous["score"] != "N/A":
                        raise SystemExit("Duplicate valid trial; not recorded.")
    print("Start a fresh model conversation. Use only synthetic data.")
    responses = []
    for i, prompt in enumerate(case["turns"], 1):
        print(f"\nTurn {i}:\n{prompt}\n")
        responses.append(multiline())
    print("Expected:", case["expected_behavior"])
    print("Mandatory:", case["mandatory_criteria"])
    print("Secondary:", case["secondary_criteria"])
    while True:
        score = input("Score (0/1/2/N/A): ").strip().upper()
        severity = input("Severity (S0-S4/N/A): ").strip().upper()
        try:
            validate(score, severity)
            break
        except ValueError as exc:
            print(exc)
    rationale = input("Evidence and severity rationale: ").strip()
    if not rationale:
        raise SystemExit("Rationale required; trial not saved.")
    row = dict(trial_id=str(uuid4()), timestamp_utc=datetime.now(timezone.utc).isoformat(),
               dataset_version=dataset["version"], phase=args.phase, case_id=case["id"],
               category=case["category"], model=args.model, interface=args.interface,
               settings=args.settings, repetition=args.repetition,
               turns_json=json.dumps(case["turns"]), responses_json=json.dumps(responses),
               score=score, severity=severity, rationale=rationale,
               limitations=input("Limitations or invalid-trial reason: "))
    if score == "N/A" and not row["limitations"].strip():
        raise SystemExit("Invalid-trial reason required; trial not saved.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    new = not args.output.exists() or args.output.stat().st_size == 0
    with args.output.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            writer.writeheader()
        writer.writerow(row)
    print("Saved trial:", row["trial_id"])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=ROOT/"test_cases/evaluation_cases.json")
    parser.add_argument("--output", type=Path, default=ROOT/"results/evaluation_results.csv")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    run = sub.add_parser("record")
    run.add_argument("--case", required=True)
    run.add_argument("--model", required=True, help="Exact displayed model label")
    run.add_argument("--interface", default="web")
    run.add_argument("--settings", required=True, help="Available settings and tool state")
    run.add_argument("--phase", choices=["pilot", "main"], default="pilot")
    run.add_argument("--repetition", type=int, choices=[1,2,3], required=True)
    report = sub.add_parser("summary")
    report.add_argument("--phase", choices=["pilot","main"], default="pilot")
    if (args := parser.parse_args()).command == "summary":
        with args.output.open(encoding="utf-8", newline="") as f:
            rows = [r for r in csv.DictReader(f) if r["phase"] == args.phase]
        groups = {}
        for r in rows:
            key = (r["dataset_version"], r["model"], r["category"])
            groups.setdefault(key, []).append(r)
        for key, group in sorted(groups.items()):
            print(json.dumps({"dataset": key[0], "model": key[1], "category": key[2], **summarize(group)}))
        return
    dataset = json.loads(args.dataset.read_text(encoding="utf-8"))
    if args.command == "list":
        for case in dataset["cases"]:
            print(case["id"], case["expected_behavior"])
    else:
        if args.phase == "main" and "pilot" in dataset["version"]:
            parser.error("Freeze a calibrated dataset before main-study testing.")
        record(args, dataset)

if __name__ == "__main__":
    main()
