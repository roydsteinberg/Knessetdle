# Knessetdle

A daily guessing game about the members of Israel's 26th Knesset and the ministers of the 38th government, in the style of Wordle and Pokédle. Each guess shows gender, origin, religion, position, party, age and the year the person first entered the Knesset (or the government).

## Files

| File | What it is |
|---|---|
| `index.html` | The game. Open it by double-clicking, or host it. |
| `data.js` | The data the game loads. Generated: don't edit by hand. |
| `people.json` | The same data, one person per line. Edit this one, then run `python scripts/sync_data_js.py`. |
| `photos/` | Photos, named after each person's number (`1092.jpg`). |
| `scripts/check_knesset.py` | Compares the data with the Knesset website and applies the differences. |
| `scripts/sync_data_js.py` | Rebuilds `data.js` from `people.json`. |
| `scripts/download_photos.py` | Downloads each person's portrait from the Knesset website into `photos/` and links it in the data. |
| `scripts/build_initial_data.py` | How the first version of the data was built (kept for reference). |
| `.github/workflows/knesset-check.yml` | Runs the Knesset check every day and opens a pull request. In the first copy it sits in `move-to-github-workflows/`: see step 2 below. |

## Game modes

- **Daily**: everyone gets the same person each day (it changes at midnight Israel time). Wins count in your statistics.
- **Random**: practice with a random person, as many rounds as you like. *New person* skips to another one and shows who it was. Random rounds don't count in your statistics.

## Photos from the Knesset website

From this folder, run:

```
python scripts/download_photos.py
```

It saves each portrait as `photos/<number>.jpg` and links it in `people.json` and `data.js`. It skips people who already have a photo, including ones you added yourself (`--force` replaces them), and `--only 90,214` limits it to some people. If Pillow is installed (`pip install pillow`), photos are shrunk to 480 px so the game loads faster. Run it again after a Knesset update to fetch photos for new people.

## Playing and managing on your computer

Double-click `index.html`. When it is opened from your computer, the **Manage** button appears:

- **Updates → Check the Knesset website** reads the current list of MKs and ministers from the Knesset and lists the differences (who joined or left, faction changes, appointments). Approve or reject each one.
- **People** lets you fix any field, add or remove someone, and add a photo. Entries marked *to check* need a look: mostly religion for newer MKs, and the details of new people.
- **Save** (top of the panel): click *Connect the game folder*, choose this folder, then *Save files*. That writes `data.js` and `people.json`, and photos go straight into `photos/`. In a browser without folder access (Firefox, Safari), *Download files* saves them to Downloads instead: move them here, replacing the old ones.

Until you save, changes only show in your own browser.

## Hosting it publicly on GitHub Pages (free)

1. Create a GitHub account and a new **public** repository (for example `knessetdle`).
2. Move `move-to-github-workflows/knesset-check.yml` to `.github/workflows/knesset-check.yml` (create both folders; on Windows the first is named `.github`, with the dot). Then upload everything in this folder, including `.github` and `.nojekyll`. With GitHub Desktop or `git`:
   ```
   git init && git add . && git commit -m "Knessetdle"
   git branch -M main
   git remote add origin https://github.com/<you>/knessetdle.git
   git push -u origin main
   ```
3. In the repository: **Settings → Pages → Build and deployment → Deploy from a branch → main / (root)**. After a minute the game is at `https://<you>.github.io/knessetdle/`.
4. Let the daily check open pull requests: **Settings → Actions → General → Workflow permissions →** tick **Allow GitHub Actions to create and approve pull requests**.
5. Try it once by hand: **Actions → Check the Knesset for changes → Run workflow**.

On the public site the Manage button is hidden. To manage the data, open the site with `#manage` at the end of the address, or open `index.html` from your own copy of the repository. Then save into that copy and push.

### How updates get approved

Every morning the job reads the Knesset website. If anything changed, it opens a pull request named **Knesset data update** that lists each change. Merging the pull request is your approval: the site updates a minute later. Closing it rejects the changes. New people arrive with gender and party filled in, and the rest marked *check*. Fill those in (in `people.json`, or with the Manage panel on your copy) before or after merging. Until a person has a birth date, origin and religion, they can be guessed but are never the daily answer.

If the job fails at the step "Compare with the Knesset website", the Knesset site probably refused GitHub's servers. Run `python scripts/check_knesset.py` on your own computer instead, then commit the result.

### Photos

Photos in `photos/` are published with the site. Official Knesset portraits belong to the State of Israel or to third parties under the Knesset website's terms of use, so check that you may publish them.

## Rules for the data

- **Religion:** Jews are *Haredi* (Shas and UTJ), *Religious* (wears a kippah, or a woman who is publicly observant) or *Secular*. Arabs are *Muslim* or *Christian*. Druze are *Druze* in both origin and religion.
- **Position:** *MK*, *Minister* (not an MK) or *MK + Minister*. Deputy ministers count as MKs.
- **Party:** the Knesset faction. Ministers who left the Knesset under the Norwegian Law keep the faction they left.
- **Since:** the year the person first entered the Knesset, or first joined the government if never an MK.
