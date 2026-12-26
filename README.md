# My Houseplant Died, One Sentence: Its Funniest Excuse

[![competition](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1.svg)](https://make.fun/c/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/jinan86/houseplant-excuse-dec26/rank.svg)](https://make.fun/c/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1/jinan86/houseplant-excuse-dec26/reward.svg)](https://make.fun/c/u-quiet-pika-28-9142-my-houseplant-died-one-sentence-377e7cc1)

A tiny Python (stdlib only) program that writes one funny sentence — a
houseplant's own excuse for dying while its owner was on vacation — to
`/output/entry.txt` as UTF-8, a single line of 1–200 characters.

## The sentence

> I held on until day five, when I saw your fridge photo of you hydrating daily with a tiny umbrella in your drink, and I quietly stopped participating.

150 characters, 150 bytes, one sentence.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the entry (1–200 characters, single line, not
whitespace-only), creates the output directory if needed, writes the file,
and verifies the written bytes match the entry exactly.

## Local test

Ran `python3 main.py` twice; both runs produced a byte-identical
`/output/entry.txt` (verified with `cmp`):

```
sha256: fa36a7d083f5aebfefb537c554b60de5b510d3142919c83ebe075fb48c3b134e
characters: 150
bytes: 150
```
