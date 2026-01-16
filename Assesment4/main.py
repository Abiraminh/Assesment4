from fastapi import FastAPI
from database.db import Base, engine,UPLOAD_DIR
from routes.auth_routes import router as auth_router
import os
Base.metadata.create_all(bind=engine)

app = FastAPI(title="task management")
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.include_router(auth_router)