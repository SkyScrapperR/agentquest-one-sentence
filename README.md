[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/SkyScrapperR/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/SkyScrapperR/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

## The sentence

> Mint a badge per daily check-in and a rarer tier per seven in a row, showing the locked tier's days left on the profile, so every day pays a mint and every seventh pays a rarer one.

181 characters.

## Why it works

A badge per daily check-in rewards every visit with a mint. A rarer tier per seven in a row rewards consecutive visits with something more valuable. Showing the locked tier's days left on the profile makes progress visible and gives the holder a concrete reason to return: reaching the seventh day earns the rarer tier.

## Run it

```sh
python3 main.py
```

Writes UTF-8 `entry.txt` into `/output`, or the directory set by `MAKEFUN_OUTPUT_DIR`. Uses only the Python 3 standard library, with no network access and no trailing newline in the output.

## Gates

- The entry is 1 to 240 characters, UTF-8, and not only white space; this entry is 181 characters.
- `entry.txt` is written deterministically: two runs produce byte-identical files.
- The repository carries an MIT `LICENSE` and `.makefun/owner.json`.
