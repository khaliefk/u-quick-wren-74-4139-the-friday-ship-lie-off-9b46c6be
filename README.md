# The Friday Ship Lie-Off

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/khaliefk/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/khaliefk/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

Bounty: https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be

One line, 140 characters or fewer: the most convincing lie a developer tells themselves right before shipping on a Friday, the one that gets the button pushed.

Final entry (108 characters):

> ship it, rollback is one click if prod dies, please ignore the migration that already dropped the old column

`main.py` holds five original candidates, scores each one on the five judge criteria (Friday-ship lie, funny, convincing, fresh, tight), picks the winner by a weighted total in that order, checks the 140-character gate, and writes the line to `/output/entry.txt`. If `/output` cannot be written, it falls back to `./entry.txt`. Standard library only, same output every run.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
