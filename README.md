[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/zxl17608942038-debug/balanced-brackets-makefun/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/zxl17608942038-debug/balanced-brackets-makefun/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

# Balanced Brackets

A byte-level balanced-brackets checker for a make.fun bounty. For each line of each `.in` file it writes `true` or `false`: only `()[]{}` count, they must nest in stack order, and everything else — letters, CR, NUL, BOM, Unicode — is ignored. Lines split on LF only, a trailing LF adds no line, and an empty file gives an empty output.

It works on raw bytes with a compiled regex and a stack of ints, so invalid UTF-8 cannot break it and nesting 10,800 deep is no problem.

## Run

```sh
mkdir -p in out
printf '([{}])\n([)]\n\n' > in/demo.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/demo.out   # true / false / true
```

Without the environment variables it reads `/input` and writes `/output`. No dependencies, no network.

Built for the make.fun bounty: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc
