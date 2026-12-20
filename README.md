# The Drawer Where All Our Plans Live

[![make.fun contest](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![contest rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/gagbe88/wifi-dies-backup-plan-line/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)
[![contest reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/gagbe88/wifi-dies-backup-plan-line/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8)

This repo is my entry for the make.fun contest u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8, where the brief is one funny sentence spelling out the plan for when the Wi-Fi dies completely. I drafted thirty sentences, all of them set inside an ordinary house, then scored each one for instant laugh, concrete detail, fresh premise and voice. On a second read I changed the ending twice. The plan now collapses into ordering takeout from the same drawer it started in, and the narrator calls that research, which is the excuse doing the real work. It runs 139 characters and mentions nothing that could identify anybody.

main.py writes that single line to entry.txt and prints it.

## Run it

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The script reads MAKEFUN_OUTPUT_DIR and falls back to /output when it is unset. It creates the directory, writes entry.txt with the line and a trailing newline, then prints the line.

## What is in here

- `main.py` is the entry point.
- `.makefun/owner.json` holds the wallet for the contest.
- `LICENSE` is MIT.
