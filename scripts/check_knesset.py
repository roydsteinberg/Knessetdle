"""Compare the game's data with the Knesset website and apply the differences to people.json and data.js.

Run by the daily GitHub job, which then opens a pull request: merging it is the approval.
You can also run it yourself:  python scripts/check_knesset.py

What it checks (from the Knesset's MK lobby data, the same source as the Knesset's "current MKs" pages):
  - MKs who joined or left the Knesset
  - party (faction) changes, including new factions
  - who is a minister, and ministers who are not MKs
It never changes gender, origin, religion, birth dates or photos of existing people. New people are added
with the fields it cannot know marked "check", so you can fill them in.
"""
import datetime, json, os, re, sys, urllib.request

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from kd_data import load, write_data

ROOT = os.path.join(here, "..")
API = "https://www.knesset.gov.il/WebSiteApi/knessetapi/MkLobby/GetMkLobbyData?lang="
MINISTER_ROLES = {1, 4, 5, 7}  # prime minister, acting PM, deputy PM, minister (deputy ministers count as MKs)


def fetch(lang):
    req = urllib.request.Request(API + lang, headers={"User-Agent": "Knessetdle data check", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def clean_name(*parts):
    return re.sub(r"\s+", " ", " ".join(p or "" for p in parts)).strip()


def norm(s):
    return re.sub(r"[\u0591-\u05C7\"'`׳״()\s.-]", "", str(s or "")).lower()


def main():
    data = load(ROOT)
    he, en = fetch("he"), fetch("en")
    if len(he.get("mks", [])) < 100:
        sys.exit("The Knesset data looks incomplete (fewer than 100 MKs); nothing was changed.")
    today = datetime.date.today()
    people = {str(p["id"]): p for p in data["people"]}
    parties = data["parties"]
    en_mk = {str(m["MkId"]): m for m in en["mks"]}
    en_gov = {str(g["MkId"]): g for g in en["governmentPositions"]}
    ministers = {str(g["MkId"]) for g in he["governmentPositions"] if g.get("RoleType") in MINISTER_ROLES}
    changes, seen = [], set()

    def party_for(fid, he_name, en_name):
        fid = str(fid)
        if fid not in parties:
            parties[fid] = {"he": he_name or en_name, "en": en_name or he_name, "color": "#5b6475"}
            changes.append(f"New party: {en_name or he_name} ({he_name})")
        return int(fid) if fid.isdigit() else fid

    def add_person(pid, p):
        p["check"] = [k for k in ("dob", "since", "eth", "rel") if not p.get(k)] + (["party"] if not p.get("party") else [])
        p.setdefault("since", today.year)
        people[pid] = p
        changes.append(f"Added: {p['en'] or p['he']} ({p['pos']}), to check: {', '.join(p['check'])}")

    for m in he["mks"]:
        pid = str(m["MkId"])
        seen.add(pid)
        e = en_mk.get(pid, {})
        party = party_for(m["FactionId"], m.get("FactionName"), e.get("FactionName"))
        pos = "both" if pid in ministers else "mk"
        if pid not in people:
            add_person(pid, {"id": int(pid), "he": clean_name(m["Firstname"], m["Lastname"]),
                             "en": clean_name(e.get("Firstname"), e.get("Lastname")), "party": party,
                             "g": "f" if m.get("GenderId") == 2 else "m", "dob": "", "pos": pos, "eth": "", "rel": ""})
            continue
        p = people[pid]
        if str(p.get("party")) != str(party):
            changes.append(f"Party: {p['en']}: {parties.get(str(p.get('party')), {}).get('en', p.get('party'))} -> {parties[str(party)]['en']}")
            p["party"] = party
        if p.get("pos") != pos:
            changes.append(f"Position: {p['en']}: {p.get('pos')} -> {pos}")
            p["pos"] = pos

    replaced = {norm(r.get("MkOut")): r for r in he.get("replacements", [])}
    for g in he["governmentPositions"]:
        pid = str(g["MkId"])
        if g.get("IsMk") or g.get("RoleType") not in MINISTER_ROLES or pid in seen:
            continue
        seen.add(pid)
        if pid not in people:
            r = replaced.get(norm(g.get("Fullname")))
            party = ""
            if r and r.get("FactionOutId"):
                party = party_for(r["FactionOutId"], r.get("FactionOut"), None)
            add_person(pid, {"id": int(pid), "he": clean_name(g.get("Fullname")),
                             "en": clean_name(en_gov.get(pid, {}).get("Fullname")), "party": party,
                             "g": "f" if g.get("Gender") == 2 else "m", "dob": "", "pos": "min", "eth": "", "rel": ""})
        elif people[pid].get("pos") != "min":
            changes.append(f"Position: {people[pid]['en']}: {people[pid].get('pos')} -> min (minister, not an MK)")
            people[pid]["pos"] = "min"

    for pid in list(people):
        if pid not in seen:
            changes.append(f"Removed (no longer an MK or minister): {people[pid].get('en') or people[pid].get('he')}")
            del people[pid]

    if not changes:
        print("No changes.")
        return
    data["people"] = list(people.values())
    data["asOf"] = today.isoformat()
    write_data(data, ROOT)
    summary = "\n".join("- " + c for c in changes)
    print(summary)
    out = os.environ.get("KD_SUMMARY_FILE")
    if out:  # used by the GitHub job for the pull request's description
        with open(out, "w", encoding="utf-8") as f:
            f.write("Changes found on the Knesset website on " + today.isoformat() + ":\n\n" + summary +
                    "\n\nMerge this pull request to apply them to the game. Fill in any field marked \"check\" first.\n")


if __name__ == "__main__":
    main()
