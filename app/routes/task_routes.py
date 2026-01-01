from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from app.database import task_collection
from app.schemas.task_schema import TaskCreate, TaskUpdate
from app.models.task_model import task_serializer
from app.core.auth_dependency import get_current_user

task_router = APIRouter()

# CREATE TASK
@task_router.post("/")
def create_task(task: TaskCreate, user=Depends(get_current_user)):
    new_task = {
        "title": task.title,
        "description": task.description,
        "completed": False,
        "owner_id": ObjectId(user["user_id"])
    }
    task_collection.insert_one(new_task)
    return {"message": "Task created"}

# GET TASKS
@task_router.get("/")
def get_tasks(user=Depends(get_current_user)):
    query = {}
    if user["role"] != "admin":
        query["owner_id"] = ObjectId(user["user_id"])

    tasks = task_collection.find(query)
    return [task_serializer(task) for task in tasks]

# UPDATE TASK
@task_router.put("/{task_id}")
def update_task(task_id: str, task: TaskUpdate, user=Depends(get_current_user)):
    db_task = task_collection.find_one({"_id": ObjectId(task_id)})
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if user["role"] != "admin" and db_task["owner_id"] != ObjectId(user["user_id"]):
        raise HTTPException(status_code=403, detail="Not allowed")

    task_collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": task.dict()}
    )
    return {"message": "Task updated"}

# DELETE TASK
@task_router.delete("/{task_id}")
def delete_task(task_id: str, user=Depends(get_current_user)):
    db_task = task_collection.find_one({"_id": ObjectId(task_id)})
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if user["role"] != "admin" and db_task["owner_id"] != ObjectId(user["user_id"]):
        raise HTTPException(status_code=403, detail="Not allowed")

    task_collection.delete_one({"_id": ObjectId(task_id)})
    return {"message": "Task deleted"}
