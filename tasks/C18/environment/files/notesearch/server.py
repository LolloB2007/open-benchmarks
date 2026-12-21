import json
import urllib.request


class Server:
    def __init__(self, url, model):
        self.url = url
        self.model = model

    def _post(self, path, body):
        request = urllib.request.Request(self.url + path, json.dumps(body).encode(), {"content-type": "application/json"})
        with urllib.request.urlopen(request, timeout=120) as answer:
            return json.load(answer)

    def embed(self, texts):
        answer = self._post("/v1/embeddings", {"model": self.model, "input": texts})
        return [row["embedding"] for row in answer["data"]]

    def unload(self):
        self._post(f"/v1/models/{self.model}/unload", {})
