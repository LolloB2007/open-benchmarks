cat > /app/desk/sender.py <<'E'
from .screen import ScreenError


def send(screen, contact, text):
    # Until Send is clicked nothing can go out, so errors up to here are safe to retry.
    screen.open_chat(contact)
    before = screen.bubbles().count(text)
    screen.type(text)
    # From here on the message may be out: one click, and no second try if the result is unclear.
    try:
        screen.click_send()
        if arrived(screen, text, before):
            return {"status": "sent"}
    except ScreenError as error:
        return {"status": "uncertain", "error": str(error)}
    return {"status": "uncertain"}


def arrived(screen, text, before, seconds=20):
    for _ in range(seconds):
        if screen.bubbles().count(text) > before:
            return True
        screen.wait(1)
    return False
E
sed -i 's/if item\["status"\] == "sent":/if item["status"] in ("sent", "uncertain"):/' /app/desk/outbox.py
