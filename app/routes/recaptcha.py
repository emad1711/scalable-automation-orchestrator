from fastapi import APIRouter
import uuid
import json

from app.services.database import SessionLocal, Task
from app.services.automation_runner import run_automation_session
router = APIRouter()

def process_task(task_id: str):
    db = SessionLocal()
    result = run_automation_session()

    task = db.query(Task).filter(Task.id == task_id).first()
    task.status = "completed"
    task.result = json.dumps(result)

    db.commit()
    db.close()


@router.post("/recaptcha/in")
def create_task():
    db = SessionLocal()

    task_id = str(uuid.uuid4())

    new_task = Task(
        id=task_id,
        status="processing",
        result=None
    )

    db.add(new_task)
    db.commit()
    db.close()

    process_task(task_id)

    return {"task_id": task_id}


@router.get("/recaptcha/res/{task_id}")
def get_result(task_id: str):
    db = SessionLocal()

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        db.close()
        return {"error": "Task not found"}

    response = {
        "status": task.status,
        "result": json.loads(task.result) if task.result else None
    }

    db.close()
    return response