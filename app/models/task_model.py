def task_serializer(task):
    return {
        "id": str(task["_id"]),
        "title": task["title"],
        "description": task["description"],
        "completed": task["completed"],
        "owner_id": str(task["owner_id"])
    }
