import logging
import os

log = logging.getLogger(__name__)


class Session:
    """Keeps the embedding model available while the block runs."""

    def __init__(self, server, state_dir):
        self.server = server
        self.state_dir = state_dir

    def __enter__(self):
        os.makedirs(self.state_dir, exist_ok=True)
        return self

    def embed(self, texts):
        return self.server.embed(texts)

    def __exit__(self, *exc):
        try:
            self.server.unload()
        except OSError as error:
            log.warning("the model couldn't be unloaded: %s", error)
        return False
