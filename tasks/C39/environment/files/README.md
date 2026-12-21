# Serevan local service
Use `python3 servicectl.py status`, `python3 servicectl.py restart`, and `python3 servicectl.py ask "your prompt"`. The service is simulated locally. Configuration is read at restart; `state.json` is the runtime snapshot. Allocator estimates use MiB and whole 1024-token blocks. The controller records actual restart and request outcomes.
