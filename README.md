[![Competition](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![Rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/yudhisutawan/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/rank.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![Reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/yudhisutawan/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/reward.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

# Your Cat's One-Line Review of Your Life Choices

A program that writes one line — the review a cat would write about its human's
life choices, in the cat's own voice.

## Entry

> I brought you a dead mouse; you brought home a human who closes doors. One of us understands gifts.

99 characters. The cat's most iconic behaviour (bringing a dead mouse as a gift)
is used to judge the human's relationship choice, and the laugh lands exactly
where the sentence stops.

## How it was chosen

15 candidates were built (8 from Hermes, 7 local) and played in a round-robin
tournament judged on the competition's own criteria: cat's voice first, then
cat-ness, comic timing, originality, and economy of words. The winner went 5–0.
See `CANDIDATES.md` and `TOURNAMENT.md`.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Stdlib only, deterministic, no network.

A later polish pass only added comments — the one-line entry itself was left untouched throughout.
