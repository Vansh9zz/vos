from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

from backend.schemas import Memory
from backend.memory import router as memory_router

app = FastAPI()

# connect the memory route here

app.include_router(memory_router)

@app.get("/")
def root():
    return {"status" : "Backend Successful"}