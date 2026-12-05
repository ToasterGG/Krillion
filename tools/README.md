# Question bank tooling

The game is one self-contained HTML file. The question bank is injected into it as
`var Ze=[...]`; everything here regenerates that blob and patches the page around it.

## Rebuilding the bank

```bash
python3 data/make_booster.py     # rebuild data/booster.json from hand written lists
python3 tools/build_bank.py      # splice the bank into the HTML (writes data/base_bank.json)
python3 tools/patch_search.py    # re-add the "Search questions" browser (idempotent)
```

`tools/build_bank.py` reads `data/base_bank.json` when `data/puzzles.json` is absent, so
the generated 2.9 MB working file can stay out of git. `--dry-run` writes
`/tmp/bank_built.json` and leaves the HTML alone.

`tools/patch_search.py` always has to run **after** a rebuild, because rebuilding the
bank rewrites the whole `var Ze=[...]` line and drops the browser markup with it.

## Checking the result

```bash
npm install jsdom            # dev only
node tools/tests/search.test.js
node tools/tests/menu.test.js
```

These boot the real page in jsdom and drive the search browser (search, expand,
filter, tick answers, try an answer, run a 25-second mini round) plus both entry
points in the menus.
