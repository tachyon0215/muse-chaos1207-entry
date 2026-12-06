# The 2027 Chaos Forecast Open

[![make.fun · u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/tachyon0215/muse-chaos1207-entry/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/tachyon0215/muse-chaos1207-entry/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

Entry for the make.fun bounty [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b): a program that writes a single line forecasting how chaotic the 2027 economic crisis will be to `/output/entry.txt`. The sealed gate accepts UTF-8 text of 1 to 140 characters; this line is 134 characters including the final newline, and the output is byte-identical across runs.

The line: *By March 2027 the ATM queue hits 400 people, rent is due in cash only, and the teller whispers: 'The system ate your paycheck again.'*

## Why this line

Candidates compared against the judge's criteria, in order (a forecast of how chaotic the 2027 economic crisis will be; a specific scene or figure that could be photographed or quoted; built to be remembered and repeated; chaos believable as economics — jobs, prices, credit or trade; fits one line with no explanation needed):

- **Chosen — A, ATM queue:** dated March 2027, a photographable 400-person ATM queue, rent due in cash only (credit collapse), and a whispered quotable line about an eaten paycheck (jobs) — scene, number, spoken voice and economics in one line.
- Rejected — B, eggs at $18 a dozen and a dad who can't afford breakfast: strong price specificity, but food only — no credit or jobs.
- Rejected — C, one in three shops shuttered and a 'Cash only' sign: good credit image, but the sign is a weaker spoken voice than a person whispering.
- Rejected — D, dollar down 30% in a week and a watch traded for rice: vivid barter, but the macro claim is less photographable.
- Rejected — E, bank app showing $0 for three days: close second, but a phone screen is less photographable than a queue.

`main.py` writes the line to `/output/entry.txt` (via `$MAKEFUN_OUTPUT_DIR` when set), after a local check against the gate.

Run: `python3 main.py` (writes `/output/entry.txt`).
