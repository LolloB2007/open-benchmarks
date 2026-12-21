from .screen import ScreenError

ATTEMPTS = 3


def send(screen, contact, text):
    screen.open_chat(contact)
    before = screen.bubbles().count(text)
    screen.type(text)
    for _ in range(ATTEMPTS):
        try:
            screen.click_send()
        except ScreenError:
            screen.wait(2)
            continue
        if arrived(screen, text, before):
            return {"status": "sent"}
    return {"status": "failed"}


def arrived(screen, text, before, seconds=6):
    for _ in range(seconds):
        if screen.bubbles().count(text) > before:
            return True
        screen.wait(1)
    return False
