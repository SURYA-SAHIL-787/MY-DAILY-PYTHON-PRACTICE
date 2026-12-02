# Question:
# Given a pickup location and available drivers, find the closest driver.
# How can a min-heap rank drivers by distance?

import heapq
from math import hypot

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Location(BaseModel):
    x: float
    y: float


class Driver(BaseModel):
    id: int
    x: float
    y: float


class DeliveryFinder:
    def __init__(self):
        self.drivers = {}

    def register(self, driver: Driver):
        self.drivers[driver.id] = driver
        return driver

    def closest(self, pickup: Location):
        if not self.drivers:
            raise HTTPException(404, "No drivers available")

        distances = [
            (hypot(driver.x - pickup.x, driver.y - pickup.y), driver.id)
            for driver in self.drivers.values()
        ]
        distance, driver_id = heapq.heappop(distances)
        return {"driver": self.drivers[driver_id], "distance": distance}


finder = DeliveryFinder()


@app.post("/drivers")
def register_driver(driver: Driver):
    return finder.register(driver)


@app.post("/drivers/closest")
def find_driver(pickup: Location):
    return finder.closest(pickup)
