# Question:
# Build a support desk that serves the highest-priority ticket first.
# How can a heap keep ticket selection efficient?

import heapq
from itertools import count

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
ids = count(1)


class TicketInput(BaseModel):
    issue: str
    priority: int = Field(ge=1, le=5)  # 5 = most urgent


class TicketDesk:
    def __init__(self):
        self.heap = []

    def add(self, ticket: TicketInput):
        ticket_id = next(ids)
        heapq.heappush(
            self.heap,
            (-ticket.priority, ticket_id, ticket.issue),
        )
        return {"id": ticket_id, **ticket.model_dump()}

    def serve(self):
        if not self.heap:
            raise HTTPException(404, "No tickets waiting")
        priority, ticket_id, issue = heapq.heappop(self.heap)
        return {"id": ticket_id, "issue": issue, "priority": -priority}


desk = TicketDesk()


@app.post("/tickets")
def create_ticket(ticket: TicketInput):
    return desk.add(ticket)


@app.get("/tickets/next")
def next_ticket():
    return desk.serve()
