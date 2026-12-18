"""Shared helpers: read and write the game's data files (people.json and data.js)."""
import json, os

def load(root):
    with open(os.path.join(root, "people.json"), encoding="utf-8") as f:
        return json.load(f)

def to_text(data):
    """One person per line, so changes are easy to read in a diff or pull request."""
    head = {k: v for k, v in data.items() if k != "people"}
    head_txt = json.dumps(head, ensure_ascii=False, separators=(",", ":"))[:-1]
    people = ",\n".join(json.dumps(p, ensure_ascii=False, separators=(",", ":")) for p in data["people"])
    return head_txt + ',"people":[\n' + people + "\n]}\n"

def write_data(data, root):
    txt = to_text(data)
    with open(os.path.join(root, "people.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)
    with open(os.path.join(root, "data.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write("// Generated from people.json. Edit people.json (or use the Manage panel), not this file.\n")
        f.write("window.KD_DATA = " + txt.rstrip("\n").replace("<", "\\u003c") + ";\n")
