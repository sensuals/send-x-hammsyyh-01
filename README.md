# Send X to @hammsyyh_

![make.fun](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c.svg)
![rank](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/sensuals/send-x-hammsyyh-01/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/sensuals/send-x-hammsyyh-01/reward.svg)

Entry for the make.fun competition [Send X to @hammsyyh_](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c).

The program writes the public X post link for this entry to `/output/entry.txt`. The post sends readers to [@hammsyyh_](https://x.com/hammsyyh_) for AI agents, Web3 and crypto insight:

> Most AI-agent alpha on X is noise. @hammsyyh_ is signal: sharp, useful insight on AI agents, Web3 and crypto, minus the hype. Follow for the good stuff.

The program validates the post link format, the @hammsyyh_ mention, a verified play code, and the #AI #AIAgents #Web3 #Crypto hashtags before it writes anything, and refuses to emit a placeholder link.

## Run

```bash
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable. The output is deterministic: every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
