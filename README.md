# 6 December 2026 in One Image

[![News 6 December](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/picusoi466-bit/news-image-06dec/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/picusoi466-bit/news-image-06dec/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A dense 1024×1024 front-page-style image summing up the world news of
**Sunday 6 December 2026** — the six stories that defined the day:

1. **F-16 down near Hormuz** — a U.S. fighter jet went down off Oman on 4 Dec;
   the U.S. is investigating possible friendly fire after the pilot was rescued
   by an uncrewed drone boat. (CNN, The Wall Street Journal)
2. **First U.S. military execution since 1961** — Fort Hood shooter Nidal Hasan
   was executed by firing squad at Fort Hood, Texas, on 5 Dec. (Associated Press)
3. **Militants storm mine in Pakistan** — gunmen hit Barrick's Reko Diq
   copper-gold mine in Balochistan on 4–5 Dec; eight people died, including
   three foreign workers. (CNN, Associated Press)
4. **Tunnel fire kills 26 in Fujian** — a truck tyre fire in the Jikeng Tunnel
   late on 4 Dec trapped a bus in thick smoke. (CCTV via Reuters)
5. **Gambia votes with marbles** — voters cast marbles into drums on 5 Dec;
   early counting puts President Adama Barrow ahead. (Associated Press, Reuters)
6. **U.S. jobs go into reverse** — employers shed 6,000 jobs in November, far
   below forecasts, the Labor Department said on 4 Dec. (Bureau of Labor Statistics)

## How it works

`entry.png` is the finished front page, drawn with PIL. `main.py` (standard
library only) copies it to the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`) and verifies its sha256 before and
after the copy.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
