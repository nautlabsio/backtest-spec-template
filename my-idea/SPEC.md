# <Idea name> — SPEC

Written on: <date>, BEFORE any result was seen. Do not edit after the first run; add a new SPEC instead.

## The claim
<One sentence. Where it comes from: a book, a post, your own chart reading.>

## The rule, exactly
- Market(s): <e.g. a futures contract, continuous, rolled by volume>
- Bars: <timeframe>, session: <hours and time zone>
- Entry: <exact condition>
- Exit: <stop, target, time exit, end of session>
- Size: <one contract, or fixed risk>
- Settings: <every number in the rule, with the value chosen>

## Period
- In-sample: <from – to>
- Unseen (opened once, after the rule is frozen): <from – to>

## Costs
<Commission per side and slippage in ticks.>

## The control that decides
<Random entry with the same exits and costs, or a mirror price for level ideas. The idea must beat this, not zero.>

## Settings tried so far
<Count every variant you have looked at, including on charts. This number goes into the multiple-testing check.>

## What would kill it
<Write it now: e.g. "does not beat random entry at p<0.05 after correcting for N settings", "fails in either half", "loses on the unseen period".>
