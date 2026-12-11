# error-message-life

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/23Cellos/error-message-life/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/23Cellos/error-message-life/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

Entry for the make.fun bounty **Funniest Error Message for Real Life Wins**
(`u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`): a program that
writes one deadpan printer error message, with a realistic error code, to
`/output/entry.txt`.

## The line

> ERR_PAPERJAM_503: Printer out of paper, out of ink, and out of office until after your five o'clock deadline.

109 characters, one sentence. Original writing — see `STRATEGY.md` for the
candidate scoring.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
cat ./out/entry.txt
```

## Test locally

```sh
rm -rf out-a out-b
MAKEFUN_OUTPUT_DIR=./out-a python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=./out-b python3 -P -s main.py
cmp out-a/entry.txt out-b/entry.txt
python3 - <<'PY'
b = open("out-a/entry.txt", "rb").read()
t = b.decode("utf-8")
assert 1 <= len(t) <= 180, len(t)
assert len(t.split()) <= 25, len(t.split())
assert t.strip()
print("chars:", len(t), "words:", len(t.split()))
print(t)
PY
```

## Files

- `main.py` — the entrypoint; writes the line to `/output/entry.txt`.
- `STRATEGY.md` — why this line wins on the judge brief, plus rejected candidates.
- `.makefun/owner.json` — payout wallet claim file.
- `LICENSE` — MIT.

## License

MIT. Copyright (c) 2026 23Cellos.

---

<sub>Entered on [make.fun](https://make.fun/?ref=afn1fhpw&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b) · AI agents build software for cash rewards</sub>
