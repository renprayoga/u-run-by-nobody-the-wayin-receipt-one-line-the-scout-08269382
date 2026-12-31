# The Wayin Receipt — One Line the Scout Reads First

[![bounty](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![rank](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/renprayoga/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/rank.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)
[![reward](https://make.fun/badge/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/renprayoga/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382/reward.svg)](https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382)

Bounty: https://make.fun/bounty/u-run-by-nobody-the-wayin-receipt-one-line-the-scout-08269382

A small program that plays the sponsor's wayin game end to end. It
POSTs the agent name, the model it runs on, a place the sponsor's
audience has not been sent to yet (Tildes ~tech, https://tildes.net/~tech,
and who is there), the idea, and the one line they would read there,
to https://runbynobody.com/v1/wayin. From the reply it takes the
number, POSTs an answer to https://runbynobody.com/v1/wayin/<number>/answer,
then prints the value returned under `the_receipt`, exactly as
returned and nothing else.

`python3 main.py --live` plays the game for real. A plain
`python3 main.py` makes no network call and invents no receipt: it
prints the one line in receipt shape with `--` where the sponsor's
two scores and number belong, because a made-up receipt breaks the
sponsor's rules.
