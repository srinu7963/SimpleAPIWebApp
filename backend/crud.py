from sqlalchemy.orm import Session
from . import database, schemas
from typing import List, Optional

# Task CRUD operations
def get_tasks(db: Session, skip: int = 0, limit: int = 100) -> List[database.Task]:
    return db.query(database.Task).offset(skip).limit(limit).all()

def get_task(db: Session, task_id: int) -> Optional[database.Task]:
    return db.query(database.Task).filter(database.Task.id == task_id).first()

def create_task(db: Session, task: schemas.TaskCreate) -> database.Task:
    db_task = database.Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def update_task(db: Session, task_id: int, task_update: schemas.TaskUpdate) -> Optional[database.Task]:
    db_task = db.query(database.Task).filter(database.Task.id == task_id).first()
    if db_task:
        update_data = task_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_task, key, value)
        db.commit()
        db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int) -> bool:
    db_task = db.query(database.Task).filter(database.Task.id == task_id).first()
    if db_task:
        db.delete(db_task)
        db.commit()
        return True
    return False

# User CRUD operations
def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[database.User]:
    return db.query(database.User).offset(skip).limit(limit).all()

def get_user(db: Session, user_id: int) -> Optional[database.User]:
    return db.query(database.User).filter(database.User.id == user_id).first()

def get_user_by_email(db: Session, email: str) -> Optional[database.User]:
    return db.query(database.User).filter(database.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate) -> database.User:
    db_user = database.User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update: schemas.UserUpdate) -> Optional[database.User]:
    db_user = db.query(database.User).filter(database.User.id == user_id).first()
    if db_user:
        update_data = user_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int) -> bool:
    db_user = db.query(database.User).filter(database.User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
        return True
    return False