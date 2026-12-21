# Signal training note
Saved 2026-11-30 | Signal training note archive

The calibration report separates p_long (available at feature timestamp) from realized returns (available after horizon). Refit using chronological training windows, never a shuffled mixture of past and future. The policy uses the observed ATR, not a volatility estimate from the realized horizon.
