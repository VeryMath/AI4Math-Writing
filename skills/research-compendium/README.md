# Research compendium

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md) · [Manifest guide](references/manifest.md)

> Give another researcher everything needed to verify the first composite among n²+n+41 for integers n=0,…,40.

The standalone [Euler bundle](examples/euler) contains its [manifest](examples/euler/manifest.json), exact [input](examples/euler/input.json), [replay program](examples/euler/replay.py) and [license](examples/euler/LICENSE). The recipient can take this directory alone and run `python3 -I replay.py` from it. Python 3.10+ and the standard library suffice. No private inputs, network access or stochastic choices are required.

| Claim ID | Evidence and check |
| --- | --- |
| first | Trial division through the integer square root of each value. Indices 0 through 39 give 40 primes. The first composite occurs at 40. |
| factor | At 40, the value 1681 equals 41². The smallest factor greater than one is 41. |

Run these checks from the Skill directory. The first validates the inventory. The second runs the reviewed example separately and feeds its JSON to the checker. Every tolerance is zero.

```bash
python3 scripts/audit.py examples/euler/manifest.json
python3 -I examples/euler/replay.py | python3 scripts/audit.py examples/euler/manifest.json --result -
```

Expect `files_checked` and then `supplied_results_match`. The latter describes the supplied numbers only. A missing original input or a declared restriction produces `restricted` and a nonzero exit. This finite calculation establishes neither prime density nor reproduction on a second device.
