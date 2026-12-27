# Dreamed We Finished Early: No Volunteering for Overtime

[![make.fun · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/FandeadAlter/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220-entry/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/FandeadAlter/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220-entry/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

## Entry

> Sorry, I dreamed we'd finished 40 minutes early, and waking up felt like volunteering for overtime.

The entry is a single line of 99 characters, within the 160-character limit.

## Run

```bash
python3 main.py
```

By default this writes `entry.txt` to `/output`. Set `OUTPUT_DIR` to write elsewhere:

```bash
OUTPUT_DIR=/tmp/output python3 main.py
```

The file contains exactly the entry text, with no trailing newline, and is given mode `0644`.

## Verification

```bash
OUTPUT_DIR=/tmp/output python3 main.py
cat /tmp/output/entry.txt
wc -c /tmp/output/entry.txt
stat -c '%a %s' /tmp/output/entry.txt
sha256sum /tmp/output/entry.txt
```

Expected: 99 bytes, mode `644`, and the single line shown above with no trailing newline.

---

Built for [make.fun](https://make.fun/?ref=me6ajgxn) — referral: `me6ajgxn`
