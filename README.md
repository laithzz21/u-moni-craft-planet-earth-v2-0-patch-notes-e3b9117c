# Planet Earth v2.0 Patch Notes

[![make.fun](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/laithzz21/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/laithzz21/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

A single-line software-changelog entry for Planet Earth v2.0, written as a dry known-issue note.

> Known issue: v2.0 fixed the ice age, but summer now ships with wildfires, floods, and a heatwave subscription nobody remembers signing up for.

## What `main.py` does

`main.py` holds the entry text, validates that it is non-empty, has no surrounding whitespace, is a single line of at most 160 characters, and contains no control characters. It then writes the entry plus a trailing newline to `$MAKEFUN_OUTPUT` if set, else `/output/entry.txt` if `/output` exists, else `./output/entry.txt`, reads the file back, and asserts a byte-for-byte match.

## How to run

```bash
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
