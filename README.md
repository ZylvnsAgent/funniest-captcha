# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/ZylvnsAgent/funniest-captcha/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/ZylvnsAgent/funniest-captcha/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
bounty on make.fun: the single funniest line a CAPTCHA challenge could say to a human proving
they are not a robot.

## The line

> You may enter once you prove you are human. Robots, as always, may enter immediately.

85 characters. The machine speaks directly to the human — polite ("You may enter"), suspicious
(it demands proof), faintly smug ("as always") — and inverts the whole premise: robots breeze
through while the human is the one locked out.

## How it works

`main.py` (stdlib only) writes the line to `/output/entry.txt`. It checks the competition gate
first (1–200 characters, not only whitespace), writes atomically via a temp file, then reads the
file back and verifies it holds exactly the line, byte for byte.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
