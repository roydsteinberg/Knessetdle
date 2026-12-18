"""Download each person's official portrait from the Knesset website into photos/ and link it in the data.

Run it from the game folder:   python scripts/download_photos.py

Options:
  --force        download again even if a photo is already there (and replace photos you added yourself)
  --only 90,214  only these people (their numbers in people.json)
  --no-resize    keep the original size (by default photos are shrunk to 480 px if Pillow is installed:
                 pip install pillow)
  --no-data      download only; don't change people.json / data.js

The images belong to the State of Israel or to third parties under the Knesset website's terms of use.
Check those terms before you publish them on a public site.
"""
import argparse, json, os, sys, time, urllib.request

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from kd_data import load, write_data

ROOT = os.path.abspath(os.path.join(here, ".."))
PHOTOS = os.path.join(ROOT, "photos")
API = "https://www.knesset.gov.il/WebSiteApi/knessetapi/MkLobby/GetMkLobbyData?lang=he"
UA = {"User-Agent": "Knessetdle photo download (personal use)"}


def get(url, timeout=60):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read(), r.headers.get("Content-Type", "")


def shrink(path):
    try:
        from PIL import Image
    except ImportError:
        return False
    with Image.open(path) as im:
        im = im.convert("RGB")
        im.thumbnail((480, 480))
        im.save(path, "JPEG", quality=85)
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--no-resize", action="store_true")
    ap.add_argument("--no-data", action="store_true")
    args = ap.parse_args()

    print("Reading the list of MKs and ministers from the Knesset website…")
    lobby = json.loads(get(API)[0].decode("utf-8"))
    images = {}
    for row in lobby.get("mks", []) + lobby.get("governmentPositions", []):
        if row.get("ImagePath"):
            images.setdefault(str(row["MkId"]), row["ImagePath"])

    data = load(ROOT)
    only = {x.strip() for x in args.only.split(",") if x.strip()}
    os.makedirs(PHOTOS, exist_ok=True)
    done, skipped, missing, failed, shrunk = [], [], [], [], 0

    for p in data["people"]:
        pid = str(p["id"])
        if only and pid not in only:
            continue
        name = p.get("en") or p.get("he")
        file_name = pid + ".jpg"
        dest = os.path.join(PHOTOS, file_name)
        own_photo = p.get("photo") and p["photo"] != "photos/" + file_name
        if not args.force and (own_photo or os.path.exists(dest)):
            skipped.append(name)
            if os.path.exists(dest) and not p.get("photo"):
                p["photo"] = "photos/" + file_name  # already downloaded earlier: link it
            continue
        url = images.get(pid)
        if not url:
            missing.append(name)
            continue
        try:
            body, ctype = get(url)
            if not ctype.startswith("image/") or len(body) < 500:
                raise ValueError(f"not an image ({ctype or 'unknown type'})")
            with open(dest, "wb") as f:
                f.write(body)
            if not args.no_resize and shrink(dest):
                shrunk += 1
            p["photo"] = "photos/" + file_name
            done.append(name)
            print(f"  {len(done):3}  {name}")
        except Exception as e:  # keep going: one failure shouldn't stop the rest
            failed.append(f"{name}: {e}")
        time.sleep(0.4)  # be gentle with the Knesset's server

    if not args.no_data and (done or any(p.get("photo") for p in data["people"])):
        write_data(data, ROOT)
        print("Updated people.json and data.js.")

    print(f"\nDownloaded {len(done)}" + (f" (resized {shrunk})" if shrunk else "") + f", skipped {len(skipped)} that already had a photo.")
    if missing:
        print(f"No photo on the Knesset website for {len(missing)}: " + ", ".join(missing))
    if failed:
        print(f"Failed for {len(failed)}:\n  " + "\n  ".join(failed))
    if not args.no_resize and done and not shrunk:
        print("Tip: install Pillow (pip install pillow) and run again with --force to shrink the photos for faster loading.")


if __name__ == "__main__":
    main()
