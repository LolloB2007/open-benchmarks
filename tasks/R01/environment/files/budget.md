# Memory budget
With my usual apps open, at most 22.0 GB is free for a model.
Need = model file + context cache + 1.0 GB for the engine. One model file is loaded once, even with several sessions, but each session has its own cache.
The engine can halve the cache with 8-bit mode, where the model supports it. I want normal 16-bit mode unless a setup only fits with 8-bit.
