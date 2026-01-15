from typing import Dict
from fastapi import FastAPI
from pydantic import BaseModel
import uuid

class Note(BaseModel):
    title: str
    content: str

app = FastAPI()

DATABASE: Dict[str, Note] = {}


def create_id() -> str:
    return uuid.uuid4().hex


@app.get('/notes')
def read_notes():
    return {"Notes": DATABASE}


@app.post('/notes')
def create_note(note: Note):
    DATABASE.update({create_id(): note})


@app.get('/notes/{note_id}')
def read_single_note(note_id: str):
    return {note_id: DATABASE.get(note_id, '404 error')}


@app.put('/notes/{note_id}')
def update_note(note_id: str, note: Note):
    note_to_update = DATABASE.get(note_id)
    if note_to_update is None: return {note_id: '404 error'}
    DATABASE.update({note_id: note})


@app.delete('/notes/{note_id}')
def delete_note(note_id: str):
    DATABASE.pop(note_id)
