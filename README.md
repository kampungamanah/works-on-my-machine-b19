# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) [![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/kampungamanah/works-on-my-machine-b19/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) [![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/kampungamanah/works-on-my-machine-b19/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A single-line entry for the make.fun bounty of the same name. The
brief asked for the excuse that comes right after "it works on my
machine" — the funniest, most specific confession wins, in at most
200 characters.

## The line

> It works on my machine because at 2:47 a.m. I hardcoded my own user ID as the only admin, tested logged in as me, and sold that as role-based access control.

157 characters. Why this one: generic excuses blame the cache or the
timezone, but the memorable failures are confessions. Hardcoding your
own user ID as the sole admin, testing exclusively as yourself, and
then demoing it as "role-based access control" is a complete little
story — the crime, the cover-up, and the sales pitch — and the 2:47
a.m. timestamp tells you exactly how tired the author was when the
decision was made. It also explains precisely why it worked on
exactly one machine on Earth: only one person on Earth was an admin.

## How it runs

`main.py` is a dependency-free Python 3 program. It normalises the
line's whitespace, verifies the length is within the 1–200 character
gate, creates `/output` if needed, and writes the line as UTF-8 to
`/output/entry.txt`.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
