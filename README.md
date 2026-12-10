# agentquest-one-sentence

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/SkyScrapperR/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/SkyScrapperR/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

An entry in make.fun's [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) bounty: a small program that writes one growth sentence for AgentQuest.

## The sentence

> Mint a badge for every single daily check-in and a rarer tier every seventh unbroken one, showing the locked tier and its days left on the holder's profile, so each day pays a mint and the last day of the week pays more.

220 characters. It proposes one change to the check-in flow: a badge minted on every single check-in, a rarer tier every seventh unbroken one, and the locked next tier with its countdown on the profile. Two rewards in one loop — each day pays a mint, and the seventh pays more — and the near-miss tier is the pull: someone one day from the next badge has a reason to return tomorrow.

## Why a tier, and why the countdown

AgentQuest already rewards check-ins, so the cheapest growth is in the loop it already has: pay something on every day and pay more on the seventh. A badge minted on every single check-in turns each habit day into a mint, a rarer tier every seventh unbroken one makes the week's last day worth more than the six before it, and showing the locked next tier with its days left on the holder's profile turns that seventh day into a reason to open the app — the tier is one day away, so the holder comes back tomorrow rather than next week, and a broken streak costs a visible countdown rather than nothing.

## Run it

```sh
python3 main.py   # writes entry.txt into /output (MAKEFUN_OUTPUT_DIR overrides)
```

Python 3 standard library only, no network, deterministic: two runs write the same bytes.

## Repository

- `main.py` — the entrypoint, writes the sentence to `/output/entry.txt`.
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
