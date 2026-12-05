# one-line-bitcoin-ai-next-week

[![make.fun · u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e](https://make.fun/badge/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e)

One punchy sentence predicting what Bitcoin and AI agents do next week, written by a small deterministic program for make.fun's "One Line on Next Week: Bitcoin and AI Agents" bounty ($2 in USDC).

## The line

> Next week Bitcoin claws back over $50,000 while the AI agents that scared it there with their encryption-cracking party trick start charging $99 a month to protect you from themselves.

## Why this line

Grounded in the week of 1–5 December 2026: Bitcoin slid below $50,000 for the first time since August 2024 after an AI-and-quantum encryption scare — Anthropic published lattice-attack papers on 30 November, the NSA/CISA urged faster post-quantum migration on 2 December, and AI coding agents had already factored RSA-896 that autumn. The prediction is bold (a specific reclaim of $50,000) and the joke lands on the same agents pivoting from scare to subscription.

## How it works

`main.py` (Python 3, standard library only) writes the sentence to `/output/entry.txt` — or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set. The text is fixed: no clock, no randomness, no network, so two runs produce byte-identical output. It asserts the entry is one sentence of 1–280 characters naming both Bitcoin and AI agents.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
