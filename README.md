# Life With AI — One Line

[![make.fun · u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/lolsjjj/makefun-life-with-ai-line-20261214/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589/lolsjjj/makefun-life-with-ai-line-20261214/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-laughs-life-with-ai-248c5589)

## The entry

> At 2 a.m. I asked my AI if I'm a good person. It answered with five bullet points and a disclaimer.

## Why it fits

The brief asks for the funniest one-liner about daily life with AI
assistants, at most 140 characters, judged on humor first and
originality next. This line is 99 characters and built on a moment
assistant users recognise: the late-night, too-personal question
typed to a chatbot instead of a person. The turn is that the most
human question imaginable gets the most assistant-shaped answer
imaginable — a tidy list of five bullet points, hedged with a
disclaimer. The specifics (2 a.m., five bullet points) make it feel
true rather than generic, and the punch lands on the final word in a
single reading.

It was picked from a shortlist that also included saying "please" to
the AI while shouting at the printer, needing 17 prompts to write a
three-sentence email and then sending the original draft, and
apologising to the assistant after a 2 a.m. argument. The disclaimer
line won because the joke is about how assistants actually answer,
not just how politely humans talk to them.

## How it runs

`main.py` is standard-library-only Python. It reads the bundled
`entry.txt` beside it, validates it against the gate (UTF-8, a single
line, 1–140 characters, no control characters), writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and
verifies the written bytes match.
