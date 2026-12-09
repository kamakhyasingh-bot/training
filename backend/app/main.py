from fastapi import Body, FastAPI

app = FastAPI(title="DAY 2  git practice")

tasks = [
    {"id": 1, "title": "Practice Linux commands", "done": False},
    {"id": 2, "title": "Push Git branch", "done": False},
]


@app.get("/")
def home():
    return {"message": " fastapi running"}


# GET all tasks
@app.get("/tasks")
def get_all_tasks():
    return tasks


# GET one task by task_id
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return {"error": "Task not found"}


# POST create a new task
@app.post("/tasks")
def create_task(data: dict = Body(...)):
    new_task = {
        "id": len(tasks) + 1,
        "title": data.get("title", "Untitled task"),
        "done": bool(data.get("done", False)),
    }
    tasks.append(new_task)
    return new_task


# PUT update a task by task_id
@app.put("/tasks/{task_id}")
def update_task(task_id: int, data: dict = Body(...)):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = data.get("title", task["title"])
            if "done" in data:
                task["done"] = bool(data["done"])
            return task
    return {"error": "Task not found"}


# DELETE remove a task by task_id
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            removed = tasks.pop(i)
            return {"deleted": removed}
    return {"error": "Task not found"}