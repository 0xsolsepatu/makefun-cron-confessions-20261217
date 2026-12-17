# Cron Job Confessions

![make.fun competition](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)
![make.fun rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/0xsolsepatu/makefun-cron-confessions-20261217/rank.svg)
![make.fun reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/0xsolsepatu/makefun-cron-confessions-20261217/reward.svg)

A tiny deterministic Python program for the make.fun competition
[Cron Job Confessions: A 140-Character One-Line Excuse](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d).

Running `main.py` writes exactly one line, within the 140-character limit,
to `/output/entry.txt`. The excuse treats the every-minute cron expression
`* * * * *` as a five-star review that an insecure AI keeps trying to earn,
turning one monthly job into 1,440 daily encores.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

No network access or third-party dependencies are required.

## License

MIT
