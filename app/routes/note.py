from fastapi import APIRouter, HTTPException, status, Depends
from app.schema import NoteCreate, NoteRead, ResponseModel
from app.database import Session, get_db_session, Note
from sqlmodel import select

note_router = APIRouter(prefix="/notes", tags=["Note"])


@note_router.get("/")
def get_all_notes(db: Session = Depends(get_db_session)):
    notes = db.exec(select(Note)).all()
    return {"message": "success", "data": notes}


@note_router.get("/{note_id}", response_model=ResponseModel[NoteRead])
def get_note_by_id(note_id: int, db: Session = Depends(get_db_session)):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"message": "success", "data": note}


@note_router.post(
    "/", response_model=ResponseModel[NoteRead], status_code=status.HTTP_201_CREATED
)
def create_note(note: NoteCreate, db: Session = Depends(get_db_session)):
    new_note = Note(title=note.title, content=note.content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return {"message": "note created", "data": new_note}


@note_router.put("/{note_id}", response_model=ResponseModel[NoteRead])
def update_note(
    note_id: int, note_data: NoteCreate, db: Session = Depends(get_db_session)
):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    note.title = note_data.title
    note.content = note_data.content
    db.add(note)
    db.commit()
    db.refresh(note)
    return {"message": "note updated", "data": note}


@note_router.delete("/{note_id}", response_model=ResponseModel[str])
def delete_note(note_id: int, db: Session = Depends(get_db_session)):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    return {"message": "note deleted", "data": f"Note with id {note_id} deleted"}
