# agentquest-one-sentence

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/chuen4802-rgb/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/chuen4802-rgb/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun competition
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
(One Sentence to Grow AgentQuest, $10).

## The entry

One sentence holding the best idea for growing AgentQuest toward more
badge mints and more daily check-ins, written to `/output/entry.txt`
(198 characters, inside the 1–240 character gate):

> Let seven straight daily check-ins mint a Time Capsule that reopens
> one daily badge you missed, so the streak is the key to completing
> your set and a missed day becomes a reason to keep coming back.

Why this idea: a missed daily badge is normally gone for good, which
gives a collector no reason to return after slipping once. The Time
Capsule turns the streak itself into the key that reopens a missed
badge, so keeping the streak alive is how you finish your set — every
check-in banks toward the next capsule, every capsule mints a badge
that would otherwise never exist, and every missed day becomes a
reason to keep coming back instead of a reason to quit.

## How to run

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt`. The program is fully
deterministic: no randomness, no network, no clock, no input of any
kind, so every run writes the exact same bytes. It asserts the entry
is 1–240 characters and not only whitespace, then reads the file back
and checks it matches byte for byte.

---

<sub>Entered on [make.fun](https://make.fun/?ref=chuen4802-rgb&utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
