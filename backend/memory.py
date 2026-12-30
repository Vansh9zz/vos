from fastapi import APIRouter
from pydantic import BaseModel
import sqlite3

from backend.schemas import Memory

router = APIRouter(prefix="/memory", tags=["Memory"])

@router.post("/")
def create_memory(memory : Memory):

    conn = sqlite3.connect('../data/vos.db')
    cursor = conn.cursor()
    # Store the memory in the database
    cursor.execute("INSERT INTO memory (title, content, memory_date, created_at) VALUES (?, ?, ?, datetime('now'))", (memory.title, memory.content, memory.memory_date))
    conn.commit()
    conn.close()

    return {"message": "Memory stored successfully!"}

@router.get("/")
def get_memories():
    conn = sqlite3.connect('../data/vos.db')
    cursor = conn.cursor()
    # Retrieve all memories from the database
    cursor.execute("SELECT id, title, content, memory_date, created_at FROM memory ORDER BY RANDOM() LIMIT 10")
    memories = cursor.fetchall()
    conn.close()

    return {"memories": [{"id": id, "title": title, "content": content, "memory_date": memory_date, "created_at": created_at} for id, title, content, memory_date, created_at in memories]}

