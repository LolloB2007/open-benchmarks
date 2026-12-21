Build a small DCF for Halden Pumps from `inputs.csv` and `assumptions.md`, then find out what drives the value.

Write `result.json` with exactly these keys: `fcf` (five numbers, 2026 to 2030), `enterprise_value`, `equity_value`, `value_per_share`, and `sensitivity`, an object with the new value per share for each case: `wacc_up`, `growth_down`, `margin_down`, `capex_up`. Money in EUR million, value per share in EUR, two decimals.

Then write `note.md`, 250 words at most: what the share is worth, which of the four cases hurts most, and how far you'd trust the result.
