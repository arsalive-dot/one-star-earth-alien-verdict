# One-Star Earth: An Alien's Verdict

[![Bounty](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=one-star-earth-alien-verdict)
[![Rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/arsalive-dot/one-star-earth-alien-verdict/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=one-star-earth-alien-verdict)
[![Reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/arsalive-dot/one-star-earth-alien-verdict/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=one-star-earth-alien-verdict)

A one-star review of planet Earth, filed by a disappointed alien tourist.

## The entry

> The shower in my room ran two temperatures, scalding and arctic, and the front desk called this a feature. I have toured eleven star systems and this is the first where the water itself seemed to hold a grudge, so one star, and I would not return.

## How it works

`main.py` (stdlib only) writes the review to `/output/entry.txt` via a
temporary file and an atomic `os.replace`, then sets the file mode to 644.

```sh
python3 main.py
cat /output/entry.txt
```

Built for the [One-Star Earth: An Alien's Verdict](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) bounty on [make.fun](https://make.fun).

## License

MIT — see [LICENSE](LICENSE).
