<p align="center"><img src="assets/banner.png" alt="Backtest spec template" width="100%"></p>

# Backtest spec template

**Write the test before you see the result.**

A template repository for testing one trading idea honestly. Press **Use this template** on GitHub, rename `my-idea/`, and fill it in, in this order:

1. `SPEC.md`: the claim, the exact rule, the period, the costs, the control that decides, and what would kill it. Written **before** the first run and never edited after.
2. `test.py`: the rule as code, writing one row per trade (result in R, after costs).
3. Run [nulltest](https://github.com/nautlabsio/nulltest) on the trades: random entry, the number of settings tried, the drawdown path.
4. `RESULT.md`: every gate, pass or fail. `KILL.json`: the one-line record.

It is the same shape we use in [backtest-graveyard](https://github.com/nautlabsio/backtest-graveyard), where the ideas that failed are kept whole. The gates are explained in its [METHOD](https://github.com/nautlabsio/backtest-graveyard/blob/main/METHOD/00-GATES.md).

## Why write the SPEC first

If you change the rule after seeing the result, you are fitting the past, and the backtest tells you nothing about the future. The SPEC is your proof to yourself that you did not.

## Not advice

Every result this produces is a hypothetical backtest. Nothing here is investment advice or a recommendation to buy or sell. Futures trading involves substantial risk of loss.

MIT licence · Naut Labs LLC · [nautlabs.io](https://nautlabs.io) · [@NautLabsiO](https://x.com/NautLabsiO) · [OKO terminal](https://okoterminal.com)
