cat > /app/notesearch/session.py <<'E'
import fcntl
import logging
import os

log = logging.getLogger(__name__)


class Session:
    """Keeps the embedding model available while the block runs.

    Every session holds a shared lock on one file. The system releases it even if the process is killed,
    so whoever can get the lock exclusively at the end knows that nobody else is using the model.
    """

    def __init__(self, server, state_dir):
        self.server = server
        self.state_dir = state_dir

    def __enter__(self):
        os.makedirs(self.state_dir, exist_ok=True)
        self._lock = os.open(os.path.join(self.state_dir, "embed.lock"), os.O_RDWR | os.O_CREAT | os.O_CLOEXEC, 0o600)
        fcntl.flock(self._lock, fcntl.LOCK_SH)
        return self

    def embed(self, texts):
        return self.server.embed(texts)

    def __exit__(self, *exc):
        try:
            fcntl.flock(self._lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.server.unload()  # still locked: a new session waits until the model is gone
        except BlockingIOError:
            pass  # somebody else is using it and will unload it
        except OSError as error:
            log.warning("the model couldn't be unloaded: %s", error)
        finally:
            os.close(self._lock)
        return False
E
