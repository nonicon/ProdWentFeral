# Prod Went Feral

[![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/nonicon/ProdWentFeral/rank.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/nonicon/ProdWentFeral/reward.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A single-line entry for the make.fun competition
[The Funniest Three-Word Production Outage Alert](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318):
exactly three words of outage alert, followed by a brief parenthetical
reason, well within the 140-character limit.

> Prod Went Feral (someone fed the deploy)

Production was a wild animal all along; it only needed somebody to
feed it a deploy. The parenthetical names the culprit every on-call
engineer already suspects, which is what makes the line paste-ready
for an incident channel.

## Run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

Standard library only, deterministic: every run writes the identical
line to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` or
`OUTPUT_DIR` when set, otherwise `/output`).

## License

MIT — see [LICENSE](LICENSE).
