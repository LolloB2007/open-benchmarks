I have a laptop with 32 GB of memory and I'm choosing local models. Everything I collected is in this folder: model cards, my own measurements, `budget.md` and a list of claims people made in `claims.md`. Which setups really work with a 64K context?

Use only these files. Write `answer.json` like this:

{"setups": {"aster": {"memory_gb": 0.0, "verdict": "fits"}, "borea": ..., "cirrus": ..., "dune": ..., "ember": ...}, "claims": {"c1": "verified", ...}}

- `memory_gb`: what the setup needs at 64K, to 2 decimals, or null if the files don't allow it
- `verdict`: "fits", "does not fit" or "unknown"
- claims: "verified" if one of my measurements shows it, "theoretical" if it only follows from a calculation with these files, "unsupported" if nothing here backs it or something contradicts it

Then write `answer.md`: what I should run and why, in under 300 words.
