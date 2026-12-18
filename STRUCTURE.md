# Structure

Liechtenstein law: the 3,689 acts Lilex lists as in force, in the two parts of the systematic collection
(Systematische Sammlung der liechtensteinischen Rechtsvorschriften, LR), whose numbering follows the Swiss SR:
`landesrecht/` (domestic law, LR 1 to 9) and `internationales-recht/` (international law, LR 0), each grouped by the
first group of the LR number. The Constitution, LR 101, is `landesrecht/1/lv/`; the Labour Act, LR 822.10, is
`landesrecht/8/lr-822-10-1967006000/`.

## Top-level folders

- `landesrecht/`: domestic law, 1,239 acts, one folder per first digit of the LR number: `1/` (176), `2/` (138),
  `3/` (30), `4/` (247), `5/` (12), `6/` (113), `7/` (114), `8/` (174), `9/` (235). `landesrecht/1/` holds the
  three acts with every version Lilex publishes: `lv/` (the Constitution, LR 101), `vrg/` (Volksrechtegesetz, LR 161)
  and `stghg/` (Staatsgerichtshofgesetz, LR 173.10).
- `internationales-recht/`: international law, 2,450 acts:
  - `0.1/` to `0.9/`, one folder per first group of the LR number: `0.1/` (115), `0.2/` (75), `0.3/` (476), `0.4/`
    (45), `0.5/` (30), `0.6/` (101), `0.7/` (66), `0.8/` (76), `0.9/` (18);
  - `0.110/`: the EEA Agreement and the notices of the EEA Joint Committee's decisions (LR 0.110, 1,448 acts), one
    folder per third group of the number, so that none holds more than 1,000: `0.110/0.110/` (the Agreement, its
    protocols and annexes, 73), `0.110/0.110.01/`, `0.110/0.110.02/`, `0.110/0.110.030/`, and `0.110/0.110.031/` to
    `0.110/0.110.044/` (81 to 99 each).
- `data/`: tables the tools read (`current-acts.json`: every current-text act with its LR number, folder name, source
  and files; `breadth-input.json` and `inputs/`: the exact inputs of the appends; `fassungen.json`: the versions of
  the three full histories; `paths.json`: each act's folder, by the name its folder had at the top of the repository
  until 2026-12-17, with the rules for a new act's folder, in the form the shared publisher reads) and the
  completeness chart.
- `tools/`: the build, append, check and reading scripts (`stand_am.py` reads an act on a given day).
- `vulnerabilities/`: possible drafting mistakes found by global-law's detectors, with `EDGE-CASES.md`;
  `visualisations/` holds only a `README.md`.

Path patterns:

- `landesrecht/<first digit>/<act>/...` for LR 1 to 9;
- `internationales-recht/0.<first digit>/<act>/...` for LR 0, except LR 0.110:
  `internationales-recht/0.110/<LR number to its third group>/<act>/...`.
- `<act>` is `lv`, `vrg` or `stghg`, or `lr-<LR number with - for .>-<Lilex id>` (`lr-0-110-031-01-1995071000` is
  LR 0.110.031.01, Lilex id 1995071000), so each folder's place follows from its name.

Until 2026-12-17 every act folder was at the top of the repository (`lv/`, `lr-822-10-1967006000/`). The commit
`Layout: Landesrecht in landesrecht/, international law in internationales-recht/` moved them, file for file, with no
change to any text, so commits and tags before it hold the old paths (the tags keep their names, such as
`lv/2003-09-15`): `git log --follow landesrecht/1/lv/art-046.md` follows a file across the move, and
`tools/stand_am.py` reads either layout.

## Inside an act folder

- `README.md`: the act's title, LR number, LGBl. number and Lilex link, and its provisions.
- `ingress.md`: title and ingress; `art-001.md`, `art-013bis.md`, ...: one file per article, each paragraph one line;
  `schluss.md` and `uebergang/`: the closing part and the transitional provisions of amending laws.
- `text.md` instead of provision files, for the 1,221 acts that cannot safely be split.
- `assets/<sha256>.<ext>`: official images embedded in the text, kept as published.
- `landesrecht/1/lv/notes.json`: the footnotes of the Constitution's official consolidation.

## Top-level files

- `README.md` (German) and `README.en.md` (English): what the repository is, the commands, how changes are credited.
- `erlasse.csv`: the amending laws (LGBl.) of the three full histories.
- `corpus.json` and `jurisdiction.json`: describe the corpus for tools that read several Lexifina law repositories.
- `REPRODUCE.md`: how the history and the appends were built and checked.
- `.gitattributes` (the image assets are binary) and `LICENSE`.

## How commits are dated

Each commit carries the day its change took effect in an `In-force:` trailer; git cannot store dates before 1970, so
the trailer, not the commit date, is the source of truth. Read one act with
`git log -- landesrecht/1/lv lv` (both paths, for the commits before the move) or
`python tools/stand_am.py <date> <act folder name> [article]`.
