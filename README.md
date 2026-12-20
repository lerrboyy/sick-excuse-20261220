# Sick Excuse — One Line

[![make.fun competition](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![make.fun rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/lerrboyy/sick-excuse-20261220/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![make.fun reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/lerrboyy/sick-excuse-20261220/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

Entry for the make.fun bounty **One Line: The Funniest Excuse for Calling in Sick**.

`main.py` writes the one-line excuse to `entry.txt` in the output directory
(argv[1], else `$OUTPUT_DIR`, else `/output`), UTF-8 with a trailing newline,
mode 0644, deterministically on every run. It clears stale output contents
(never the directory itself), validates the 1–160 character single-line gate
before writing, and writes atomically via a same-directory temp file + rename.

## Run

```sh
python3 main.py /output
cat /output/entry.txt
```

## License

MIT
