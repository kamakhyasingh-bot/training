from fastapi.responses import JSONResponse

from app.services.task_service import (
    add_task_service,
    delete_task_service,
    get_all_tasks_service,
    get_task_service,
    update_task_service,
)


def add_task_controller(body: dict) -> JSONResponse:
    task, error = add_task_service(body)
    if error:
        return JSONResponse(status_code=400, content={"error": error})
    return JSONResponse(status_code=201, content={"data": task})


def get_all_tasks_controller() -> JSONResponse:
    return JSONResponse(status_code=200, content={"data": get_all_tasks_service()})


def get_task_controller(task_id: str) -> JSONResponse:
    task = get_task_service(task_id)
    if not task:
        return JSONResponse(status_code=404, content={"error": "Task not found"})
    return JSONResponse(status_code=200, content={"data": task})


def update_task_controller(task_id: str, body: dict) -> JSONResponse:
    task, error = update_task_service(task_id, body)
    if error:
        status = 404 if error == "Task not found" else 400
        return JSONResponse(status_code=status, content={"error": error})
    return JSONResponse(status_code=200, content={"data": task})


def delete_task_controller(task_id: str) -> JSONResponse:
    if not delete_task_service(task_id):
        return JSONResponse(status_code=404, content={"error": "Task not found"})
    return JSONResponse(status_code=200, content={"message": "Task deleted"})