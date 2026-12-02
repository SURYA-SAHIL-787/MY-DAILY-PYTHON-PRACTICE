# Question:
# Allow each user only 5 API requests per minute.
# How can a deque efficiently discard old request timestamps?

from collections import defaultdict, deque
from time import monotonic

from fastapi import FastAPI, Header, HTTPException

app = FastAPI()


class RateGuard:
    def __init__(self, limit=5, window=60):
        self.limit = limit
        self.window = window
        self.requests = defaultdict(deque)

    def allow(self, user_id: str):
        now = monotonic()
        times = self.requests[user_id]

        while times and now - times[0] >= self.window:
            times.popleft()

        if len(times) >= self.limit:
            return False

        times.append(now)
        return True


guard = RateGuard()


@app.get("/profile")
def get_profile(x_user_id: str = Header()):
    if not guard.allow(x_user_id):
        raise HTTPException(429, "Try again later")
    return {"user_id": x_user_id, "status": "allowed"}
