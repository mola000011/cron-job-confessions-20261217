#!/usr/bin/env python3
"""Cron Job Confessions entry: one-line excuse, <=140 chars, stdlib only."""
import os

TEXT = "I ran 1,440 times today instead of once a month, because the gossip waits for no cron."
# 86 chars, one line: the blunder (1,440 runs vs once a month) + the gossip twist as punchline.

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
