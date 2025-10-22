"""
CRUD operations for tasks
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_
from models import Task, TaskStatus
from schemas import TaskCreate, TaskUpdate
from typing import List, Optional

def create_task(db: Session, task: TaskCreate) -> Task:
    """Create a new task"""
    db_task = Task(description=task.description, status=task.status)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_task(db: Session, task_id: int) -> Optional[Task]:
    """Get a task by ID"""
    return db.query(Task).filter(Task.id == task_id).first()

def get_tasks(db: Session, status: Optional[TaskStatus] = None, skip: int = 0, limit: int = 100) -> List[Task]:
    """Get all tasks, optionally filtered by status"""
    query = db.query(Task)
    if status:
        query = query.filter(Task.status == status)
    return query.offset(skip).limit(limit).all()

def update_task(db: Session, task_id: int, task_update: TaskUpdate) -> Optional[Task]:
    """Update a task"""
    db_task = get_task(db, task_id)
    if not db_task:
        return None
    
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int) -> bool:
    """Delete a task"""
    db_task = get_task(db, task_id)
    if not db_task:
        return False
    
    db.delete(db_task)
    db.commit()
    return True

def mark_task_status(db: Session, task_id: int, status: TaskStatus) -> Optional[Task]:
    """Mark a task with specific status"""
    db_task = get_task(db, task_id)
    if not db_task:
        return None
    
    db_task.status = status
    db.commit()
    db.refresh(db_task)
    return db_task
