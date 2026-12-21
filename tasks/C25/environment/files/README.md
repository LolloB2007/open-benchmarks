# desk

Sends messages through the messenger window on the desktop.

- `sender.send(screen, contact, text)` sends one message and returns `{"status": ...}`.
- `outbox.Outbox(path, screen)` keeps messages in a JSON file: `add(contact, text)`, `run()` (called every few minutes), `items()`.
- Statuses: `sent`, `failed` (it certainly didn't go out; `run()` tries again next time), `uncertain` (it may have gone out).

## The screen

- `screen.open_chat(contact)` raises `ScreenError` if the chat can't be opened.
- `screen.type(text)` replaces what is in the text field. `screen.field()` returns what is in it.
- `screen.click_send()` clicks Send. It can raise `ScreenError` when the window reacts slowly, before or after the click has landed.
- `screen.bubbles()` returns the texts shown in the chat, oldest first. A sent message can take a while to appear, and reading them can raise `ScreenError`.
- `screen.wait(seconds)` waits.
