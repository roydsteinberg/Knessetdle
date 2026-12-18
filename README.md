# Knessetdle · כנסתדל

A daily guessing game about the members of Israel's Knesset and government, in the spirit of Wordle and [Pokédle](https://pokedle.net/). Guess today's MK or minister: every guess reveals how close you are on seven traits.

**Play:** https://roydsteinberg.github.io/Knessetdle/

The game runs in Hebrew and English with no sign-up and no server: it's a single HTML page.

## How to play

Type a name and pick someone from the list. Each guess adds a row of tiles:

| Column | What it compares |
|---|---|
| Gender | Male / female |
| Origin | Jewish / Arab / Druze |
| Religion | Secular / Religious / Haredi (Jews), Muslim / Christian (Arabs), Druze |
| Position | MK, minister who is not an MK, or both |
| Party | Knesset faction |
| Age | Age today |
| Since | Year first entered the Knesset (or the government, for ministers who were never MKs) |

- **Green**: exact match.
- **Orange**: partial match. For Position, *MK + minister* against *MK only* or *minister only*.
- **Red**: no match. For Age and Since, the arrow behind the number shows whether the answer is higher or lower.

Guesses are unlimited. There are two modes:

- **Daily**: everyone gets the same person. It changes at midnight Israel time. Wins count toward your statistics: streaks, win rate and guess distribution.
- **Random**: practice rounds with a random person. These don't count toward your statistics.

Progress and statistics are stored only in your browser.

## The data

The game covers the 120 members of the **26th Knesset** and the ministers of the **38th government**. The data comes from the [Knesset website](https://main.knesset.gov.il/mk/apps/mklobby/main/current-knesset-mks/all-current-mks) and the Knesset's open data. Rules for the columns that need a judgement call:

- **Religion**: Shas and UTJ members are *Haredi*. Other Jewish members are *Religious* if they wear a kippah (for women: if publicly observant), otherwise *Secular*. Druze members are *Druze* in both origin and religion.
- **Position**: deputy ministers count as MKs.
- **Party**: ministers who left the Knesset under the Norwegian Law keep the faction whose seat they gave up.

Found a mistake? Please open an issue, or a pull request that changes `people.json`.

## Running it yourself

```
git clone https://github.com/roydsteinberg/Knessetdle.git
```

Open `index.html` in a browser. Nothing needs to be installed or built.

**Photos** are the official Knesset portraits, in `photos/`. To fetch portraits for people added later, run:

```
python scripts/download_photos.py
```

This downloads each missing portrait into `photos/` and links it in the data. Anyone without a photo is shown by their initials.

## Keeping the data up to date

When `index.html` is opened from your own computer (or with `#manage` at the end of the address), a **Manage** button appears:

- **Updates → Check the Knesset website**: reads the current list of MKs and ministers from the Knesset and lists every difference (who joined or left, faction changes, appointments). Approve or reject each one.
- **People**: edit anyone's details, add or remove people, and add photos. Entries the data marks as *to check* are listed first.
- **Save**: in Chrome or Edge, *Connect the game folder*, then *Save files*, writes `data.js`, `people.json` and photos straight into the folder. Other browsers download the files instead.

From the command line:

| Command | What it does |
|---|---|
| `python scripts/check_knesset.py` | Compares the data with the Knesset website and applies the differences. New people are marked *check* for the details it can't know. |
| `python scripts/sync_data_js.py` | Rebuilds `data.js` after you edit `people.json` by hand. |
| `python scripts/download_photos.py` | Downloads portraits (`--force` to replace, `--only 90,214` for some people). |

The GitHub Actions workflow `.github/workflows/knesset-check.yml` runs `check_knesset.py` every morning. If anything changed, it opens a pull request named **Knesset data update** that lists each change. Merging the pull request approves the changes, and closing it rejects them. You can also run it by hand from the Actions tab. In a fork, allow it under **Settings → Actions → General → Workflow permissions → Allow GitHub Actions to create and approve pull requests**.

## Files

| Path | Contents |
|---|---|
| `index.html` | The whole game |
| `people.json` | The data, one person per line: edit this |
| `data.js` | The same data for the game to load (generated, don't edit) |
| `photos/` | Portraits, named after each person's number |
| `scripts/` | The data scripts above, plus `build_initial_data.py`, which built the first version of the data |
| `.github/workflows/` | The daily Knesset check |

## Disclaimer

Knessetdle is a fan-made game and is not affiliated with or endorsed by the Knesset or the Government of Israel. The data may lag behind the latest changes. The Religion column follows the game's rules above and isn't a statement about anyone's beliefs. Portraits come from the Knesset website, and their rights belong to the State of Israel or to third parties under that site's terms of use.
