# Watchtower | MVP 1 · Log Analyzer

## The first question

The campus portal team wants to know how many login attempts failed this morning. The sample contains eight fictional events. Can you distinguish a failed login from a person viewing a report about failures?

## Run the reader

Open the extracted Watchtower folder in VS Code. Choose Terminal → New Terminal and run the following commands in PowerShell. The project uses Python 3 and its standard library.

```powershell
python watchtower.py
python -m unittest -v
```

The final summary should say `Records: 8`. Three tests check the existing reader. You can pass a different UTF-8 text file with `python watchtower.py "my sample.log"`. Use synthetic data for exercises.

## Trace a single row

Open `watchtower.py` next to `sample.log`. Start with the second row.

| Field | Example | Meaning |
| --- | --- | --- |
| 0 | 2026-12-16T09:01:12Z | Time in UTC |
| 1 | LOGIN_FAILED | Event type |
| 2 | user=arun | Fictional account |
| 3 | ip=192.0.2.21 | Example address |
| 4, if present | topic=LOGIN_FAILED | Extra information |

1. Python starts at the bottom guard and calls `main()`. With no argument, it selects the sample beside the script.
2. `show_log(path)` opens the file. The `with` block closes it when the block ends.
3. `for line in log` reads one row per iteration. `strip()` removes surrounding whitespace, including the newline.
4. `continue` skips the rest of the iteration for a blank row. `total` counts the remaining rows. It does not validate their format yet.
5. The final print is outside the loop, so you get one summary after the last row.

## Your first feature · v0.2

Add a summary line showing how many rows have the event type `LOGIN_FAILED`. Keep the existing output. Try it yourself before requesting a review.

- Set up a second counter. Decide which lines run once and which run for every record.
- Try `"time LOGIN_OK user=maya".split()` in the Python shell. Which element holds the event?
- Consider a one-word row. It counts as a nonblank record, but has no event type.

| Check | Expected records | Expected failed logins |
| --- | --- | --- |
| Original sample | 8 | 3 |
| A copy with only the final report event | 1 | 0 |
| A copy containing only the word `incomplete` | 1 | 0 |
| Empty file | 0 | 0 |

The existing tests cover the reader only. Once your counts match, add a test for the new summary. Ask Codex to review your attempt and explain one edge case without editing the solution.

## What makes MVP 1 complete?

The command-line tool should parse this format, report malformed rows, filter by event or username, summarize counts and export the results. Demonstrate it on a second synthetic file and include tests for blank, incomplete and valid records. Additional log formats can follow once the first format works.
