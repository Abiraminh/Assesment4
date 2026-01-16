from pydantic import BaseModel
from datetime import date

class Signup(BaseModel):
    username: str
    password: str


class Login(BaseModel):
    username: str
    password: str

class TaskCreate(BaseModel):
    title: str
    description: str
    due_date: date
    priority: str
