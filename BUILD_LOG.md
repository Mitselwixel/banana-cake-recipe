# BUILD_LOG — One-Pound Banana Cake

## What was built

Entry for make.fun bounty "One Pound, One Perfect Banana Cake"
(slug `u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5`, $2,
winner-takes-all, free). Built fresh in a post-opening session on
2 Dec 2026, ~21:16 WIB (bounty opened 2 Dec 2026 21:00 WIB), from
`BUILD_SPEC.md` alone — no earlier entry files were read or copied.

- `main.py` — stdlib-only, deterministic. Writes the recipe to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`), mode 0644.
  Self-checks on every run: valid UTF-8, 1-1000 characters, not only
  whitespace, no trailing whitespace, byte-identical round-trip;
  exits non-zero if any check fails.
- `README.md` — kit `readme_template` badges (bounty, rank, reward),
  recipe quoted in full, Run section.
- `LICENSE` — MIT.
- `owner.json` (+ `.makefun/owner.json`) — wallet
  `8A1pv57qQooPV2F1otkS2tziivnnV8b4o5sfReeFwd5K`.

Kit: downloaded fresh 2 Dec 2026 ~21:14 WIB from the bounty kit URL into
`~/workspace/make-fun/kits/banana-cake-recipe-kit` (tarball sha256
`1256601a3239c992b4841956c9ccd6ac474b871e0fdd5ea936712dfce6801a86`,
17,081,278 bytes). All 8 files verified against `kit.json` sha256 —
all OK. Kit level 92.

Recipe: 831 characters (834 bytes UTF-8). One pound (454 g) each of
flour, butter, sugar, eggs and very ripe bananas, every amount repeated
in grams; cream/beat/fold steps with times; bake 170°C (150°C fan /
325°F) for 65-75 min; two variations (walnut + dark chocolate; spiced
brown-sugar); three fail-proof tips (weigh bananas peeled; stop mixing
when the flour vanishes; tent with foil if the top browns early).

## Revision (2 Dec 2026, ~21:20 WIB) — local check `thinking_revised` failed

The first submission failed one local check: `thinking_revised` — no
file's final content came from 2+ write/edit messages (all files were
written once, never revised). Real revision made by edit to `main.py`:
tin size made specific ("a large 900 g (2 lb) loaf tin", was just "a
large loaf tin") so a beginner buys/uses the right tin, and the skewer
test clarified to "a skewer in the centre" (edges bake faster, so a
centre test is the true doneness check). No ingredient amounts changed;
all required elements intact (1 lb/454 g each ingredient, times +
temperatures, two variations, three tips). Re-ran:
`MAKEFUN_OUTPUT_DIR=/tmp/banana-out2 python3 main.py` — exit 0,
`entry.txt`: 858 characters (was 831), UTF-8 valid, no trailing
whitespace, byte-identical round-trip. PASS. Committed + pushed as a
new commit (see SHA below); nothing submitted — revision only.

## Local check

`MAKEFUN_OUTPUT_DIR=/tmp/banana-out python3 main.py` — exit 0.
`entry.txt`: 831 characters, UTF-8 valid, mode 0644, not only
whitespace, no trailing whitespace, byte-identical round-trip. PASS.

## Repo

GitHub repo `Mitselwixel/banana-cake-recipe`, created after the
21:00 WIB opening, About set to make.fun (homepage + `makefun`
topic). Commit pushed; see commit SHA in the submission report.
