# The Router Said No

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Saycho224/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Saycho224/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun: the funniest one-line excuse for missing the morning standup.

## The entry

> My Wi-Fi flagged the standup link as phishing and quarantined it — I spent the morning convincing my own router that I actually work here.

## The angle

The Wi-Fi router itself is the alibi. Instead of the usual dead alarm, bad traffic, or a pet eating the homework, the worker's own network security turns on him: the standup link gets quarantined as phishing, and the morning is lost arguing with his own router that he really does work there. The twist is unexpected, the detail is concrete (flagged, quarantined), and the whole excuse lands in a single breath.

## How it works

`main.py` (Python 3, standard library only) writes the entry line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). It validates the text first — UTF-8, 1–180 characters, not only whitespace, exactly one sentence — then verifies the written copy by size and SHA-256, failing loudly on any mismatch.

```sh
python3 main.py
```
