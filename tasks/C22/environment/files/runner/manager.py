from .project import settings


class Manager:
    def __init__(self, folder, clock):
        self.clock = clock
        self.minutes = settings(folder).get("approval_minutes")
        self.requests = {}

    def request(self, text):
        number = len(self.requests) + 1
        self.requests[number] = {"text": text, "status": "open", "since": self.clock()}
        return number

    def status(self, number):
        item = self.requests[number]
        if item["status"] == "open" and self.minutes is not None and self.clock() - item["since"] >= self.minutes * 60:
            item["status"] = "expired"
        return item["status"]

    def approve(self, number):
        return self._decide(number, "approved")

    def refuse(self, number):
        return self._decide(number, "refused")

    def _decide(self, number, status):
        if self.status(number) != "open":
            return False
        self.requests[number]["status"] = status
        return True
