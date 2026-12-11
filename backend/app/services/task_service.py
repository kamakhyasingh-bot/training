from app.models.task import (
    delete_task_by_id,
    get_all_tasks,
    get_task_by_id,
    insert_task,
    update_task_by_id,
)


def add_task_service(data: dict):
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return None, "Title is required"

    description = data.get("description", "")
    if not isinstance(description, str):
        return None, "Description must be a string"

    completed = data.get("completed", False)
    if not isinstance(completed, bool):
        return None, "Completed must be true or false"

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "completed": completed,
    }
    return insert_task(task), None


def get_all_tasks_service() -> list:
    return get_all_tasks()


def get_task_service(task_id: str):
    return get_task_by_id(task_id)


def update_task_service(task_id: str, data: dict):
    if not data:
        return None, "Provide at least one field to update"

    updates = {}

    if "title" in data:
        if not isinstance(data["title"], str) or not data["title"].strip():
            return None, "Title cannot be empty"
        updates["title"] = data["title"].strip()

    if "description" in data:
        if not isinstance(data["description"], str):
            return None, "Description must be a string"
        updates["description"] = data["description"].strip()

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return None, "Completed must be true or false"
        updates["completed"] = data["completed"]

    if not updates:
        return None, "No valid fields to update"

    updated_task = update_task_by_id(task_id, updates)
    if not updated_task:
        return None, "Task not found"

    return updated_task, None


def delete_task_service(task_id: str) -> bool:
    return delete_task_by_id(task_id)