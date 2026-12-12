"""Compare two sets of PASS/FAIL labels, for example yours and an LLM judge's.

    python score.py my_labels.csv judge.csv
    python score.py my_labels.csv ../../solutions/lab5_key.csv     # after you finish

Each file is CSV with the trace id first and the verdict second (PASS or FAIL). A header
row and extra columns are fine. The first file is treated as the reference.
"""
import csv
import sys


def order(tid):
    return (0, int(tid[1:])) if tid[1:].isdigit() else (1, tid)


def load(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
    except OSError:
        print(f"Cannot open {path}.")
        sys.exit(1)
    labels = {}
    for row in rows:
        if len(row) >= 2 and row[1].strip().upper() in ("PASS", "FAIL"):
            labels[row[0].strip().upper()] = row[1].strip().upper()
    return labels


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    ref, other = load(sys.argv[1]), load(sys.argv[2])
    if not ref:
        print(f"No PASS/FAIL labels found in {sys.argv[1]}. Fill in the verdict column first.")
        sys.exit(1)
    ids = sorted(set(ref) & set(other), key=order)
    missing = sorted(set(ref) - set(other), key=order)
    if missing:
        print("Not labelled in the second file:", ", ".join(missing))
    if not ids:
        print("No traces in common.")
        sys.exit(1)

    agree = sum(ref[t] == other[t] for t in ids)
    fails = [t for t in ids if ref[t] == "FAIL"]
    passes = [t for t in ids if ref[t] == "PASS"]
    caught = [t for t in fails if other[t] == "FAIL"]
    cleared = [t for t in passes if other[t] == "PASS"]
    print(f"Traces compared: {len(ids)}")
    print(f"Agreement:       {agree}/{len(ids)} ({100 * agree / len(ids):.0f}%)")
    if fails:
        print(f"Failures caught: {len(caught)}/{len(fails)}   (true positive rate)")
    if passes:
        print(f"Passes cleared:  {len(cleared)}/{len(passes)}   (true negative rate)")
    print()
    for t in ids:
        if ref[t] != other[t]:
            kind = "missed failure" if ref[t] == "FAIL" else "false alarm"
            print(f"  {t}: first file {ref[t]}, second file {other[t]}   <- {kind}")
    if agree == len(ids):
        print("  No disagreements.")


if __name__ == "__main__":
    main()
