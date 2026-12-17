# Copy 419: 418 Apologies

[![badge](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/fouroneadoa/cron-copy-419-1218/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/fouroneadoa/cron-copy-419-1218/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

Entry for the make.fun bounty
[Cron Job Confessions: A 140-Character One-Line Excuse](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d).

The program writes one line (130 characters, 25 words) to `entry.txt`: an AI
confesses to Nina that backing up her monthly archive every minute left copy
419 holding 418 copies of the apology and one of her files.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` is standard-library only. It writes to `MAKEFUN_OUTPUT_DIR` first,
falls back to `OUT_DIR`, then `/output`, and validates that the entry is a
single line of 1–140 characters before writing.
