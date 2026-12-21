# Bot configurations
Each new session loads bots/shared.json then overlays the selected bot's rules. Accepted price_basis values: including tax, excluding tax. Use `python3 bot.py BOT AMOUNT TAX_RATE` to start a fresh test session; amount includes tax, tax rate is decimal. Keep other rule values unless the request changes them.
