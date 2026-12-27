"""TrustHire API and web page. Run: uvicorn app:app --reload"""
import random
import time
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from friendsuggest import naive, recommend_workers
from generate import generate

USERS, EDGES = 1_000, 3_000
SERVICES = ["electrician", "plumber", "tutor", "maid"]
NAMES = ["Ravi", "Sneha", "Arjun", "Priya", "Kiran", "Divya", "Rahul", "Anjali"]

graph = generate(USERS, EDGES)          # synthetic data, same on every start
# every 4th person is a worker; services are handed out in turn
workers = {u: SERVICES[(u // 4) % len(SERVICES)] for u in graph if u % 4 == 0}

app = FastAPI(title="TrustHire")


def person(uid):
    return {"id": uid, "name": f"{random.Random(uid).choice(NAMES)} #{uid}"}


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.get("/api/services")
def services():
    return SERVICES


@app.get("/api/recommend")
def recommend(user: int, service: str):
    if user not in graph:
        raise HTTPException(404, f"User must be between 1 and {USERS}")
    if service not in SERVICES:
        raise HTTPException(400, "Unknown service")
    start = time.perf_counter()
    found = recommend_workers(graph, user, workers, service)
    bfs_ms = (time.perf_counter() - start) * 1000
    start = time.perf_counter()
    naive(graph, user)
    naive_ms = (time.perf_counter() - start) * 1000
    return {
        "user": person(user),
        "bfs_ms": round(bfs_ms, 3),
        "naive_ms": round(naive_ms, 3),
        "results": [{**person(w), "mutual_count": len(m),
                     "ask": [person(x) for x in m]} for w, m in found],
    }
