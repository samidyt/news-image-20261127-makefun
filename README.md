# 27 November 2026 in one image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/samidyt/news-image-20261127-makefun/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/samidyt/news-image-20261127-makefun/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up the world news of Friday 27 November 2026 — built for the [make.fun news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127).

![The entry image](entry.png)

## What the image shows

Five stories from the morning of Friday 27 November 2026 (reported overnight 26–27 Nov UTC; Reuters/AP):

1. **The Gulf (lead)** — the IRGC says two oil tankers hit sea mines near Oman's Khasab; the Houthis say they hit Saudi Arabia's largest refinery; Riyadh says it shot down two missiles aimed at the capital.
2. **Gaza** — Israel kills nine, including a Hamas-appointed minister; Hamas weighs its response.
3. **New Zealand** — the final election count is due today; it decides the centre-right coalition's slim 67-of-131 majority.
4. **Islamabad** — Pakistan, Saudi Arabia and Turkey open two days of Mecca-alliance defence talks (27–28 Nov).
5. **Ukraine** — Russia hits two grain ships near Odesa ports, Kyiv says.

Plus a news strip: Congo Ebola cases pass 12,000; Serbia sets a 27 December vote; Norse Atlantic bankruptcy warning.

## How it works

`main.py` (Python 3.13, standard library only) validates `entry.png` — PNG signature, 1024×1024, at most 1 MiB — and copies it to `$MAKEFUN_OUTPUT_DIR` (default `/output`), verifying the copy byte-for-byte. No network, no randomness.

```sh
python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Licence

MIT — see [LICENSE](LICENSE).

Referral code: `yza5v0ew`
