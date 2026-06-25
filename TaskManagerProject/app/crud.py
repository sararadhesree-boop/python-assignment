from sqlalchemy.orm import Session
from .models import Task

def create_task(db, task):
    db_task = Task(
        title=task.title,
        description=task.description
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task


def get_tasks(db):
    return db.query(Task).all()


def get_task(db, task_id):
    return db.query(Task).filter(
        Task.id == task_id
    ).first()


def update_task(db, task_id, updated):
    task = get_task(db, task_id)

    if task:
        task.title = updated.title
        task.description = updated.description
        task.status = updated.status

        db.commit()
        db.refresh(task)

    return task


def delete_task(db, task_id):
    task = get_task(db, task_id)

    if task:
        db.delete(task)
        db.commit()

    return task