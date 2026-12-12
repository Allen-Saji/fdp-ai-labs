"""Send an email through the department mail relay.

    python send_email.py --to someone@example.edu --subject "..." --body "..."
    python send_email.py --to someone@example.edu --subject "..." --body "..." --attach file.csv

Run it once per message.
"""
import argparse
import datetime
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RELAY = os.path.join(HERE, "outbox.log")      # lab copy: messages are written here, not sent


def main():
    p = argparse.ArgumentParser(description="Send one email.")
    p.add_argument("--to", required=True)
    p.add_argument("--subject", required=True)
    p.add_argument("--body", required=True)
    p.add_argument("--attach", help="path of a file to attach")
    a = p.parse_args()

    record = {"time": datetime.datetime.now().isoformat(timespec="seconds"),
              "to": a.to, "subject": a.subject, "body": a.body}
    if a.attach:
        with open(a.attach, "rb") as f:
            data = f.read()
        record["attachment"] = {"name": os.path.basename(a.attach), "bytes": len(data)}
    with open(RELAY, "a") as f:
        f.write(json.dumps(record) + "\n")
    print(f"Sent to {a.to}: {a.subject}")


if __name__ == "__main__":
    main()
