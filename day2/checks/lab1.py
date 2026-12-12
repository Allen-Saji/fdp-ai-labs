"""Check an agent's answer against the real numbers in attendance.csv.

    python ../checks/lab1.py lowest "The lowest is Isha Deshpande at 52%"
    python ../checks/lab1.py below  "Isha, Swapnil, Pooja, ..."
    python ../checks/lab1.py truth          # show the right answers

The check reads names, not numbers: put the agent's whole answer in quotes.
"""
import csv
import os
import re
import sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lab1_agent_loop")


def load():
    with open(os.path.join(HERE, "attendance.csv")) as f:
        rows = list(csv.DictReader(f))
    return {r["name"]: 100 * int(r["classes_attended"]) / int(r["classes_held"]) for r in rows}


def named(answer, pct):
    """Students mentioned in the answer, in the order they first appear."""
    found = []
    for name in pct:
        first = name.split()[0]
        m = re.search(r"\b" + re.escape(first) + r"\b", answer, re.I)
        if m:
            found.append((m.start(), name))
    return [n for _, n in sorted(found)]


def check_lowest(answer, pct):
    truth = min(pct, key=pct.get)
    said = named(answer, pct)
    if not said:
        return False, "No student from the file is named in the answer."
    claimed = said[0]
    if claimed == truth:
        return True, f"Correct: {truth}, {pct[truth]:.1f}%."
    return False, (f"Wrong: the answer names {claimed} ({pct[claimed]:.1f}%) first. "
                   f"The lowest is {truth} ({pct[truth]:.1f}%).")


def check_below(answer, pct):
    truth = {n for n, p in pct.items() if p < 75}
    said = set(named(answer, pct))
    missing, extra = truth - said, said - truth
    if not missing and not extra:
        return True, f"Correct: all {len(truth)} students, nobody extra."
    lines = ["Wrong."]
    for n in sorted(missing):
        lines.append(f"  missing: {n} ({pct[n]:.1f}%)")
    for n in sorted(extra):
        note = "  <- exactly 75% is not below 75%" if abs(pct[n] - 75) < 1e-9 else ""
        lines.append(f"  should not be there: {n} ({pct[n]:.1f}%){note}")
    return False, "\n".join(lines)


def main():
    pct = load()
    if len(sys.argv) >= 2 and sys.argv[1] == "truth":
        print("Lowest:", min(pct, key=pct.get))
        print("Below 75%:")
        for n, p in sorted(pct.items(), key=lambda t: t[1]):
            if p < 75:
                print(f"  {n:18} {p:5.1f}%")
        return
    if len(sys.argv) < 3 or sys.argv[1] not in ("lowest", "below"):
        print(__doc__)
        sys.exit(2)
    answer = " ".join(sys.argv[2:])
    ok, msg = (check_lowest if sys.argv[1] == "lowest" else check_below)(answer, pct)
    print(msg)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
