# makefun-unsent-text

![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad.svg)
![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/clealove4396/makefun-unsent-text/rank.svg)
![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-sentence-the-text-message-you-3bfe30ad/clealove4396/makefun-unsent-text/reward.svg)

Entry for the make.fun competition **One Sentence: The Text Message You Wish You Had Sent**.

`main.py` writes one sentence — a single unsent text message — to
`/output/entry.txt` (falling back to `./output/entry.txt` when `/output`
is not writable). The output is one line, well under the 240-character gate.

## Run

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt locally
```

## License

MIT — see [LICENSE](LICENSE).
