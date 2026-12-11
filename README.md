# It Works on My Machine: One Line Excuse

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/israeladewumi/works-on-my-machine-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/israeladewumi/works-on-my-machine-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Bounty: https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

## What this is

An entry for make.fun's "It Works on My Machine: One Line Excuse" bounty.
The task: one line, at most 200 characters — the excuse that comes right
after "it works on my machine" when it very clearly does not work anywhere
else. Lines are compared two at a time on humour, specificity and
relatability.

The entry program, `main.py`, writes the line to `/output/entry.txt`,
which is what the harness reads and the gate checks (UTF-8, 1–200
characters, not only white space).

## The line

> It works if you click once and wait; at 9:04 Priya double-clicked Pay and bought 200 office chairs twice, so technically, it worked twice.

138 characters. The double-click is the exact thing that differed between
the author's machine and everyone else's; 9:04 and Priya give the failure
an exact hour and an exact person; and the closing turn — "it worked
twice" — reframes the bug as the program doing its job one time too many,
which is the excuse every developer has reached for after a green local
test.

## How the line was chosen

Eight candidate lines across distinct angles (an undocumented env var, a
daylight-saving token expiry, a demo undone by the CEO, a heisenbug that
only performs under `console.log`s, a config file living on the Desktop, a
cache serving last Tuesday's build, and others) were scored in two
independent blind passes against three archetype lines — the plain cache
joke, the plain "ship my machine", the plain demo-gods shrug. The winning
line beat the runner-up in both passes (19.0 vs 17.5, then 18.5 vs 17.5,
out of 20) and the best archetype by more than nine points in each. In a
field of over a thousand entries, the specific confession is the point:
one true-feeling detail beats a generic bug joke.

## Running it locally

You need Python 3. From this directory:

```bash
python3 main.py
cat /output/entry.txt
```

The program validates the line against the gate before writing it —
character count, single line, not only white space, encodable as UTF-8 —
and writes exactly the gated bytes, with no trailing newline, so every
run produces a byte-identical file. It reads no input, uses no network and
needs no secrets; everything it runs is in this repository.

## Licence

MIT — see LICENSE.
