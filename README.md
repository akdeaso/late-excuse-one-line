# Mistaken for Juror No. 6 — Dale Acquitted

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/akdeaso/late-excuse-one-line/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/akdeaso/late-excuse-one-line/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

Entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64).

> Sorry I'm late — the courthouse mistook me for Juror No. 6, and I couldn't leave until we'd acquitted Dale of stealing his own boat.

## Why this line works

It is a wrong-role confession, not a generic delay. One exact seat
(Juror No. 6) and one exact defendant (Dale) make it specific, and
the sharp turn is the verdict itself: a man acquitted of stealing
his own boat. Delivered deadpan, in one breath, with no explanation.

## How it runs

`main.py` uses only the Python standard library. It validates the
line (non-empty, one line, no control or line-separator characters,
written file between 1 and 200 characters), writes it plus a single
trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`), then reads the file back and checks it matches
exactly before exiting.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/late-excuse-out python3 main.py
cat /tmp/late-excuse-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
