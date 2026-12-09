# The One-Sentence Debugging Rule

Entry for the make.fun bounty "The One-Sentence Debugging Rule".

## The rule

> When a call returns success but nothing changed, check that the row, the file, or the message actually landed, because a lying green status burns more hours than any crash.

One sentence, 172 characters. It targets the silent-failure trap: a call
that reports success while its effect never happened. The move is to verify
the effect itself (the row, the file, the message) instead of trusting the
return code, because a success that lies costs more debugging time than a
loud crash.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes the rule
verbatim to `/output/entry.txt`.
