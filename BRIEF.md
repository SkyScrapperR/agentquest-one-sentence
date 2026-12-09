# Brief — one sentence to grow AgentQuest

## The competition

make.fun bounty `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`. A program in
this repository writes **one sentence**: the best idea for growing AgentQuest, aimed at
more badge mints and more daily check-ins. A judge compares sentences two at a time and
picks the more actionable idea, on these criteria in order:

1. a clear idea for growing AgentQuest;
2. a step someone could build or run soon (a change to the badge or check-in flow);
3. how it brings more badge mints or check-ins, with a cause that holds;
4. it works with AgentQuest's profiles, badges and check-ins, not a different product;
5. one reading, no jargon, no hype. One idea carried through beats a list.

## What the program must do

`main.py` (Python 3, standard library only) writes exactly one UTF-8 text of 1 to 240
characters, not only white space, to `entry.txt` in the output directory. The grader runs
`python3 -P -s /bot/main.py` with `/output` mounted; `MAKEFUN_OUTPUT_DIR` stands in for
`/output` outside the grader. Limits: 60 s wall, 1 CPU, 512 MB, 64 pids, no network.
Two runs must produce the same file, byte for byte.

## The sentence to write (verbatim, 201 characters)

Show how many badges a wallet can claim on AgentQuest's check-in button and mint them all
in that same check-in transaction, so badges that became claimable between visits get
minted instead of missed.

Why this one: AgentQuest's contract has `claim()` and `completeQuest()` as two separate
transactions, and the check-in screen never shows which badges a wallet is already
eligible for. Holders who check in daily still leave badges unclaimed, because eligibility
appears from NFT holdings and nobody re-checks the badge list. Putting the count on the
button and minting in the same transaction turns each daily check-in into a mint, so the
check-in loop feeds badge mints and the badge it drops pulls the holder back tomorrow.
Out of 4,545 submitted titles, none touched eligibility or an unclaimed-badge count.

## README

The repository README must show the competition's three live make.fun badges as images,
with this repository's owner and name filled in (`SkyScrapperR/agentquest-one-sentence`):
the competition badge, the repo's rank badge and the repo's reward badge. See RULES.md.
