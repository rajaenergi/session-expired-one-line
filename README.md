# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rajaenergi/session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rajaenergi/session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

One-line entry for the make.fun bounty [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

## The line

> Your session has expired. We logged you out for your security right after you pressed Submit, deleting the 47-field form and the cover letter you typed in this tiny box. Please start over.

## Why this line works

It picks the single most painful second for the popup to appear — right after pressing Submit — and turns the system's favorite excuse, "for your security," into the knife. The losses are concrete and recognizable: a 47-field form and a cover letter squeezed into a tiny text box, the kind of writing nobody can reproduce from memory. Then it ends the way every real session-expired popup ends, with total indifference: "Please start over."

## Run it

```bash
python main.py
```

Prints the line and writes it to `entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output` if that variable is not set.

## How it was built

Three candidate lines were drafted around different painful moments (the long form, the lost message, and the submit-button betrayal), each checked against the 199-character limit. The submit-button version won for its specific detail and cold ending, and a web search confirmed its phrasing is original. `main.py` asserts the length and single-line constraints, prints the line, and writes it to `entry.txt`.
