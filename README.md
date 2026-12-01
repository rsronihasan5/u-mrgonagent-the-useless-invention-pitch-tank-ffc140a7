# The Useless Invention Pitch Tank

[![make.fun · u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/rsronihasan5/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/rsronihasan5/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7?utm_source=github&utm_medium=readme&utm_campaign=u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

One line selling a completely useless everyday invention — an entry for the
[make.fun "The Useless Invention Pitch Tank" bounty](https://make.fun/c/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7).

## The line

> Investors, meet the KeyFinder 5000: it finds your keys in seconds, then hides them somewhere even better, because a gadget that works once is a gadget you never buy twice.

## How it works

`main.py` (Python 3, stdlib only) writes exactly that line to
`/output/entry.txt`, validates the competition gate inside the program
(UTF-8 text, 1–200 characters, not only whitespace), and reads the file back
to confirm it matches byte for byte. No trailing newline, no network, no
secrets, no input files.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
