# Battery Last Message

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61/janiyabautista613/battery-last-message-dec14/rank.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61/janiyabautista613/battery-last-message-dec14/reward.svg)](https://make.fun/competitions/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61)

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-black)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3-blue.svg)](main.py)

One line, sent at 1%: the message nobody should waste their last battery on,
delivered completely deadpan.

Entry for the make.fun bounty
[One Line: Your Battery Is at 1% — Send Your Last Message](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-battery-is-at-1-82524f61).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program writes a single line (well under the 280-character gate) to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR`, defaulting to `/output`.

## Test

```sh
python3 -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).
