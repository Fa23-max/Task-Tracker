"""
FastAPI application for Task Tracker
"""
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
import uvicorn
import os
from dotenv import load_dotenv

from database import get_db, engine, Base
from models import Task, TaskStatus
from schemas import TaskCreate, TaskUpdate, TaskResponse
import crud

# Load environment variables
load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(title="Task Tracker API", version="1.0.0")

@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Task Tracker API is running"}

@app.post("/tasks/", response_model=TaskResponse)
async def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    """Create a new task"""
    try:
        db_task = crud.create_task(db=db, task=task)
        return db_task
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/tasks/", response_model=List[TaskResponse])
async def get_tasks(status: Optional[TaskStatus] = None, db: Session = Depends(get_db)):
    """Get all tasks, optionally filtered by status"""
    tasks = crud.get_tasks(db=db, status=status)
    return tasks

@app.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int, db: Session = Depends(get_db)):
    """Get a specific task by ID"""
    task = crud.get_task(db=db, task_id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, task_update: TaskUpdate, db: Session = Depends(get_db)):
    """Update a task"""
    task = crud.update_task(db=db, task_id=task_id, task_update=task_update)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task"""
    success = crud.delete_task(db=db, task_id=task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}

@app.patch("/tasks/{task_id}/mark-in-progress", response_model=TaskResponse)
async def mark_task_in_progress(task_id: int, db: Session = Depends(get_db)):
    """Mark a task as in progress"""
    task = crud.mark_task_status(db=db, task_id=task_id, status=TaskStatus.IN_PROGRESS)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.patch("/tasks/{task_id}/mark-done", response_model=TaskResponse)
async def mark_task_done(task_id: int, db: Session = Depends(get_db)):
    """Mark a task as done"""
    task = crud.mark_task_status(db=db, task_id=task_id, status=TaskStatus.DONE)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

if __name__ == "__main__":
    # Get configuration from environment
    host = os.getenv("API_HOST", "127.0.0.1")
    port = int(os.getenv("API_PORT", 8000))
    
    # Run the server
    uvicorn.run(app, host=host, port=port)
