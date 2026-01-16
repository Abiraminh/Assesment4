from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models.models import User, Task
from schemas.schemas import Signup, Login, TaskCreate
from utils.security import hash_password, verify_password
from utils.auth import create_access_token
from services.service import upload_file
from fastapi import UploadFile,File
router = APIRouter()
@router.post("/signup")
def signup(data: Signup, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == data.username).first()
    if existing_user:
        return{"message":"Username already exists"}

    user = User(
        username=data.username,
        password=hash_password(data.password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"message": "Signup successful"}


@router.post("/login")
def login(data: Login, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not verify_password(data.password, user.password):
        return{"message":"Invalid"}

    token = create_access_token({"username": user.username})
    return {
        "token": token,
        "username": user.username
    }

@router.post("/tasks")
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        priority=task.priority
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return db.query(Task).all()

@router.post("/uploadfile")
def upload_file_data(file:UploadFile=File(...), db: Session = Depends(get_db)):
    return upload_file(file)
@router.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskCreate, db: Session = Depends(get_db)):
    existing_task = db.query(Task).filter(Task.id == task_id).first()
    if not existing_task:
        return{"message" :"Task not found"}

    existing_task.title = task.title
    existing_task.description = task.description
    existing_task.due_date = task.due_date
    existing_task.priority = task.priority

    db.commit()
    db.refresh(existing_task)
    return existing_task


@router.delete("/tasksdel/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return{"message":"Task not found"}

    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

