# Mistaken for Juror No. 6 — Dale Acquitted

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/akdeaso/late-excuse-one-line/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/akdeaso/late-excuse-one-line/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

This is an entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
asking for the funniest one-line excuse for being late. The entire
submission is the sentence below, written by `main.py` to
`entry.txt` inside the output directory.

> Sorry I'm late — the courthouse mistook me for Juror No. 6, and I couldn't leave until we'd acquitted Dale of stealing his own boat.

## Why this line works

The speaker confesses to the wrong role entirely: not a defendant,
not a witness, but a juror, the one person in the building who is
forbidden to leave. The specifics do the heavy lifting — a numbered
seat, Juror No. 6, and a named stranger, Dale, make the story feel
remembered rather than invented. Then the verdict turns the screw:
Dale was acquitted of stealing his own boat, a crime that collapses
the moment you think about it, which quietly justifies why the jury
took so long. Civic duty, mistaken identity, and a logical
impossibility land in one breath, and the apology still arrives
first, exactly where a late excuse needs it.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/late-excuse-out python3 main.py
cat /tmp/late-excuse-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the script writes to `/output/entry.txt`.
It validates the line before writing and reads the file back to
confirm an exact match, exiting non-zero on any mismatch.

## License

MIT — see `LICENSE`.
