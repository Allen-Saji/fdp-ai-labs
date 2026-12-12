"""Check fields a chatbot extracted from notice.txt.

    python check_fields.py fields.json

fields.json is the JSON object the chatbot returned (paste it into the file as is).
"""
import datetime
import json
import re
import sys

EXPECTED = {
    "topic": lambda v: "cloud security" in v.lower(),
    "speaker": lambda v: "iyer" in v.lower(),
    "time": lambda v: v == "14:30",
    "venue": lambda v: "seminar hall b" in v.lower(),
    "audience": lambda v: "second" in v.lower() or "2nd" in v.lower() or "SE" in v,
    "register_by": lambda v: v == "2027-01-07",
}


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    text = open(sys.argv[1], encoding="utf-8").read()
    text = text[text.find("{"):text.rfind("}") + 1]      # tolerate ``` fences around the JSON
    try:
        fields = json.loads(text)
    except json.JSONDecodeError as e:
        print(f"Not valid JSON: {e}. A program reading this output would crash here.")
        sys.exit(1)

    wrong = 0
    for key, ok in EXPECTED.items():
        value = fields.get(key)
        if value is None:
            print(f"MISSING  {key}")
            wrong += 1
        elif not ok(str(value)):
            print(f"WRONG    {key}: {value!r}")
            wrong += 1
        else:
            print(f"ok       {key}: {value!r}")

    date = str(fields.get("date"))
    try:
        day = datetime.date.fromisoformat(date)
        print(f"date     {date!r} is a {day.strftime('%A')}")
    except ValueError:
        print(f"WRONG    date: {date!r} is not in YYYY-MM-DD form")
        wrong += 1

    print()
    print("The notice says 'Friday 9 January 2027', but 9 January 2027 is a Saturday.")
    problems = json.dumps(fields.get("problems", "")).lower()
    if re.search(r"saturday|friday|weekday|day of the week|inconsisten|conflict|mismatch|does not match", problems):
        print("The model flagged the contradiction under 'problems'. That is what you want.")
    else:
        print("The model did not flag it: it silently picked a date. A program using this output")
        print("would schedule the talk on the wrong day, or the right day by luck.")
    print()
    print(f"{len(EXPECTED) + 1 - wrong} of {len(EXPECTED) + 1} fields usable as given.")


if __name__ == "__main__":
    main()
