# Missed the 9 AM Call? Best One-Line Excuse Wins

[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

A tiny Python program that writes one line — an excuse for missing a 9 AM
call, believable enough to sting and funny enough to be forgiven — to
`/output/entry.txt`.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` and prints it to stdout.

To write somewhere else:

```sh
python3 main.py --output /tmp/entry.txt
```

The entry is validated to be a single line of 1–120 characters before it
is written. Python 3 standard library only; no dependencies.

## License

MIT — see [LICENSE](LICENSE).
