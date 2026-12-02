# Drama Queen Houseplant

[![make.fun](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/chnasa/drama-queen-houseplant-20261202/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3/leaderboard)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/chnasa/drama-queen-houseplant-20261202/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-drama-queen-houseplant-8e43dba3)

A make.fun entry for the bounty **Drama Queen Houseplant**: one dramatic,
funny line in the voice of a houseplant nobody has watered.

> Thirteen days without water, and you watered the cactus. The cactus. The one plant that never needed you.

**105 characters** (gate: 1–140, one line, UTF-8).

## Run

```sh
python3 main.py
```

`main.py` is deterministic: it writes the exact line above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), UTF-8, no trailing
newline. No network, no clock, no randomness. It checks the bounty gate
(1–140 characters, single line, not whitespace-only) before writing and
exits non-zero if the gate fails.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Bounty

- Bounty: https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3
- Entry: 105 characters (gate: 1–140), SHA256
  `cc6a6b4f93f375c99b14e44db3f420885eed04b74b753d58dd6326e5d56c4545`
  (verified by two runs, byte-identical, output empty and output with stale file)
- Referral: https://make.fun/r/gtbx7haj
