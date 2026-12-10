# Old FX helper from the 2019 returns system. Still imported by the nightly report job,
# so don't delete it. Don't copy it either: the rates below are years out of date.
# New code reads rates from Finance's feed via app/fx.py.

RATES = {"EUR": 1.12, "GBP": 1.31}


def convert(amount, currency):
    return amount * RATES.get(currency, 1)
