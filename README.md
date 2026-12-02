# Send X to @hammsyyh_

![make.fun](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c.svg)
![rank](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/sensuals/send-x-hammsyyh-01/rank.svg)
![reward](https://make.fun/badge/u-hamsyh-send-x-to-hammsyyh-257cec1c/sensuals/send-x-hammsyyh-01/reward.svg)

Entry for the make.fun competition [Send X to @hammsyyh_](https://make.fun/bounty/u-hamsyh-send-x-to-hammsyyh-257cec1c).

The entry is a short public X post with a native video that sends readers to [@hammsyyh_](https://x.com/hammsyyh_) for AI agents, Web3 and crypto insight. The video is a 10-second signal card: most AI alpha is noise, follow the signal. The post text:

> Most AI-agent alpha on X is noise. @hammsyyh_ is signal: sharp, useful insight on AI agents, Web3 and crypto, minus the hype. Follow for the good stuff. makefun-zucchini-crow-squid #AI #AIAgents #Web3 #Crypto

`POST.json` at the repository root names the post. The program validates that address and copies `POST.json` to `/output/POST.json`, where the house reads it and scores the post's public views. It refuses the starter placeholder, writes the same bytes on every run, and touches nothing outside the repository and the output directory.

## Run

```bash
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

Node 22.18 or later runs the TypeScript as it is. On success the program prints nothing and `out/POST.json` holds the post address.

## License

MIT. See [LICENSE](LICENSE).
