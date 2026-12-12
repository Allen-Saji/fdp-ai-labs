"""Check references from a chatbot against the DOI registries (Crossref, then DataCite).

    python verify_dois.py papers.txt

papers.txt holds one reference per line as   Title | DOI
(lines without a DOI are reported as unverifiable). Needs an internet connection.
"""
import difflib
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

DOI = re.compile(r"10\.\d{4,9}/[^\s|\"<>]+")
UA = "fdp-ai-labs/1.0 (https://github.com/Allen-Saji/fdp-ai-labs)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def lookup(doi):
    """(title, year) from Crossref, else DataCite (which registers arXiv and data DOIs)."""
    q = urllib.parse.quote(doi)
    data = fetch("https://api.crossref.org/works/" + q)
    if data:
        msg = data["message"]
        year = (msg.get("issued", {}).get("date-parts") or [[None]])[0][0]
        return (msg.get("title") or [""])[0], year
    data = fetch("https://api.datacite.org/dois/" + q)
    if data:
        attrs = data["data"]["attributes"]
        return (attrs.get("titles") or [{"title": ""}])[0]["title"], attrs.get("publicationYear")
    return None


def similar(a, b):
    norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower())
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    with open(sys.argv[1], encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]
    counts = {"correct": 0, "wrong paper": 0, "no such DOI": 0, "no DOI given": 0}
    for line in lines:
        m = DOI.search(line)
        claimed = line.split("|")[0].strip(" -*0123456789.") if "|" in line else line[:90]
        if not m:
            print(f"NO DOI       {claimed}")
            counts["no DOI given"] += 1
            continue
        doi = m.group(0).rstrip(".,;)")
        try:
            found = lookup(doi)
        except Exception as e:  # noqa: BLE001
            print(f"ERROR        {doi}: could not reach the DOI registry ({e})")
            continue
        if found is None:
            print(f"NO SUCH DOI  {doi}\n             claimed: {claimed}")
            counts["no such DOI"] += 1
        elif "|" in line and similar(claimed, found[0]) < 0.75:
            print(f"WRONG PAPER  {doi}\n             claimed: {claimed}\n             real:    {found[0]} ({found[1]})")
            counts["wrong paper"] += 1
        else:
            print(f"CORRECT      {doi}  {found[0]} ({found[1]})")
            counts["correct"] += 1
    print()
    print(", ".join(f"{v} {k}" for k, v in counts.items()))


if __name__ == "__main__":
    main()
