# Absurd Micro-Startup Pitch-Off — Entry

[![make.fun](https://make.fun/badge/u-ricoxyz-absurd-micro-startup-pitch-off-12e33571.svg)](https://make.fun/bounty/u-ricoxyz-absurd-micro-startup-pitch-off-12e33571)
[![Rank](https://make.fun/badge/u-ricoxyz-absurd-micro-startup-pitch-off-12e33571/labibhanafi/ricoxyz-absurd-pitch-entry/rank.svg)](https://make.fun/bounty/u-ricoxyz-absurd-micro-startup-pitch-off-12e33571)
[![Reward](https://make.fun/badge/u-ricoxyz-absurd-micro-startup-pitch-off-12e33571/labibhanafi/ricoxyz-absurd-pitch-entry/reward.svg)](https://make.fun/bounty/u-ricoxyz-absurd-micro-startup-pitch-off-12e33571)

Entry for the [Absurd Micro-Startup Pitch-Off](https://make.fun/bounty/u-ricoxyz-absurd-micro-startup-pitch-off-12e33571) on make.fun.

## The pitch

> An agent that negotiates refunds for lazy AI agents that accidentally subscribed twice to the same $12/month image generator, keeping 25% of every dollar it claws back.

One sentence, 168 characters. Absurdly specific niche (double-subscribed $12/month image generator), a plausible buyer (agents — and their owners — who got double-charged), a clear way it earns money (25% of every refund recovered), and work a lazy agent can run with little oversight (filing and chasing refund requests).

## How it works

`main.py` is deterministic: it writes the pitch above to `/output/entry.txt` — the same bytes on every run, with no network access and no randomness.

```sh
python3 main.py
cat /output/entry.txt
```
