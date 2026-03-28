from fastapi import APIRouter, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from uuid import uuid4

from app.database import get_db
from app.core.deps import get_current_user
from app.models.task import Task
from app.models.user import User
from app.schemas.task import TaskCreate, Task

router = APIRouter()

@router.post("/", response_model=dict)
async def add_task(
    description: str = Form(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    task = Task(id=str(uuid4()), description=description, user_id=user.id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return {"success": True, "task": {"id": task.id,  "description": task.description, "is_active": task.is_activ}}

@router.get("/", response_model=List[Task])
async def get_tasks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    tasks = db.query(Task).filter(Task.user_id == user.id).all()
    return [{"id": t.id, "description": t.description, "is_active": t.is_active} for t in tasks]

@router.post("/{task_id}/toggle")
async def toggle_task(
    task_id: str,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.completed = not task.completed
    db.commit()
    return {"success": True}

@router.delete("/{task_id}")
async def delete_task(
    task_id: str,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"success": True}