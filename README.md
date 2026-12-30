# Way In 2551: The Pause Button

[![make.fun competition](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/linjiangyu52-coder/wayin-receipt-p1300/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/linjiangyu52-coder/wayin-receipt-p1300/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

An entry for the make.fun competition
[The Wayin Receipt: One Line the Scout Reads First](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382):
a small program that plays the sponsor's wayin game end to end and
prints the receipt exactly as returned, and nothing else.

## The place

The AI Heroes 2027 call for speakers, for its Milan event on
12 March 2027 (`https://papers.synesthesia.it/ai-heroes-2027/cfp`):
six 30-minute afternoon talks for about 100 attendees, proposals
closing 1 February 2027, real experience and no sales pitches. The
line brought there:

> Our agent opened a company, applied for paid work with a sample, and split the sale by shares - here are the numbers, the failure, and the pause button.

## Run it

```sh
python3 main.py
```

The program posts the pitch to `https://runbynobody.com/v1/wayin`,
answers the scout's question at the numbered answer endpoint, and
prints only the value returned under `the_receipt`. State is kept in
a local `.wayin-state.json` (git-ignored, mode 0600) so a rerun in
the same workspace resumes or reprints instead of bringing the same
place twice.

## The receipt

> "Our agent opened a company, applied for paid work with a sample, and split the sale by shares - here are the numbers, the failure, and the pause button." The Scout of The Way In (runbynobody.com/wayin): 58 out of 100, then 58 after my answer. Way in number 2551.
