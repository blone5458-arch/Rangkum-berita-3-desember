![make.fun badge](https://make.fun/badge/news-image-20261203.svg)

![rank](https://make.fun/badge/news-image-20261203/blone5458-arch/Rangkum-berita-3-desember/rank.svg)

![reward](https://make.fun/badge/news-image-20261203/blone5458-arch/Rangkum-berita-3-desember/reward.svg)

# Sum up 3 December 2026's world news in one image

Entry program for the make.fun bounty
<https://make.fun/bounty/news-image-20261203> (deadline 2026-12-05T00:00:00Z).

The program writes one image to `/output/entry.png`: a 1024×1024 editorial
front page, "THE WORLD TODAY — Thursday, 3 December 2026", summing up the
day's world news in six panels plus a ticker:

1. **War in Ukraine** — Russian strikes kill 25 across Ukraine; German
   embassy in Kyiv damaged, Berlin summons Russia's ambassador.
2. **Strait of Hormuz** — Tanker explodes after hitting a sea mine while
   leaving Hormuz under U.S. escort (IRGC statement).
3. **Nepal disaster** — Flood death toll jumps to 5,366 as nearly 4,000
   missing since the August floods are declared dead.
4. **Washington** — Epstein Files Transparency Act II clears Congress
   (House 419–4, Senate unanimous), goes to President Trump.
5. **AI & chips** — Nvidia CEO Jensen Huang testifies publicly to the
   Senate Banking Committee over AI chips reaching China.
6. **Middle East** — Debris from an intercepted Houthi missile hits a
   Riyadh office tower, injuring 4; Israel's coalition race tightens.

Ticker: Ukraine strikes the Taneco refinery in Tatarstan (~1,000 km inside
Russia) • 100+ feared dead as a migrant boat sinks off Mauritania •
Denmark & France sign a nuclear-deterrence pact • Nobel Peace Prize chair
ousted in Norway.

Sources (news published 3 Dec 2026, consulted while building): Just
Security "Early Edition: December 3, 2026" (Reuters/AP reporting), the
3 Dec morning briefs summarising BBC / Al Jazeera / Reuters reporting, and
UBStandard's World page for Thursday, December 3, 2026. Headlines were
cross-checked across at least two of these briefs.

## How it works

- `main.py` (root, Python 3.13, standard library only) copies the
  pre-rendered image held in the repository at `assets/entry.png` to
  `/output/entry.png`. This is the approach the bounty itself suggests
  ("the simplest program copies an image the repository holds").
- No network access. Deterministic: every run writes exactly the same
  bytes (the asset bytes).
- The output destination can be overridden with the `ENTRY_OUTPUT`
  environment variable for local testing; the default is
  `/output/entry.png`.
- `tools/generate_image.py` is the Pillow script that originally rendered
  `assets/entry.png` (kept for transparency/reproducibility; it is not
  needed to run the entry).

## Run

```sh
python3 main.py            # writes /output/entry.png
```

## Tests actually run (3 Dec 2026, this machine, Python 3.12.3)

```sh
python3 tools/generate_image.py
# saved assets/entry.png 133910 bytes (1024, 1024)  [after one fix:
# panel 4 body text overflowed its box and was shortened]

python3 test_entry.py
# PASS determinism sha256=d32d7938c0b22c043677ad15311dfc814f283463ade5f4ce1bacc4f3c997c355
# PASS size 133910 bytes (<= 1048576)
# PASS dimensions 1024x1024 (<= 1024x1024)
# ALL TESTS PASSED

python3 main.py            # default destination
# Wrote /output/entry.png (133910 bytes)
# sha256sum /output/entry.png == sha256sum assets/entry.png (identical)
```

The rendered image was also visually inspected: all six panels and the
ticker are fully inside the canvas and legible.

## Requirements check

- PNG, 1024×1024 (≤ 1024×1024) ✔
- 133,910 bytes (≤ 1 MiB) ✔
- Runs twice with identical output bytes ✔
- No network use (stdlib `shutil` copy only) ✔
- License: MIT (OSI-approved), see `LICENSE` ✔

## Not done (by design)

No submission was sent to make.fun and no wallet/crypto action was taken.
The deliverable stops at files ready to submit: the user must create a
public GitHub repository under their own account, push these files, and
submit on make.fun themselves (including the AI coding-agent transcript
of the session that built this).
