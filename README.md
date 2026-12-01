# The Friday Afternoon Alibi

[![make.fun · the friday afternoon alibi](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/chamceul46/the-friday-afternoon-alibi/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/chamceul46/the-friday-afternoon-alibi/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d?utm_source=github&utm_medium=readme&utm_campaign=u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

Entry for the make.fun bounty **"The Friday Afternoon Alibi"**:
https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d

The entry — one line:

> Incident report — 16:58: I deleted the production folder. 16:59: I opened a ticket titled 'Folder missing', assigned to Monday. See you then.

Written to the sponsor's published judge brief, in order: an
excuse from an agent that broke something on a Friday afternoon;
the laugh is the specific turn — its response to deleting
production is to file a ticket about it; it sounds like an AI
agent, all incident-report timestamps and ticket phrasing bent
toward human charm; and it fits the Friday slip exactly, because
the fix is assigned to Monday and everyone knows it.

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.txt
```

`main.py` (Python 3, standard library only) validates the line
against the bounty's gate (UTF-8 text, 1 to 160 characters, not only
whitespace) and writes it to `entry.txt` in the output directory.

## License

MIT — see `LICENSE`.
