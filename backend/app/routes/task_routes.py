from fastapi import APIRouter, Body
from fastapi.responses import JSONResponse

from app.controllers.task_controller import (
    add_task_controller,
    delete_task_controller,
    get_all_tasks_controller,
    get_task_controller,
    update_task_controller,
)

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("")
def add_task(
    body: dict = Body(
        ...,
        example={"title": "Buy groceries", "description": "Milk and bread", "completed": False},
    )
) -> JSONResponse:
    return add_task_controller(body)


@router.get("")
def get_all_tasks() -> JSONResponse:
    return get_all_tasks_controller()


@router.get("/{task_id}")
def get_task(task_id: str) -> JSONResponse:
    return get_task_controller(task_id)


@router.patch("/{task_id}")
def update_task(
    task_id: str,
    body: dict = Body(..., example={"completed": True}),
) -> JSONResponse:
    return update_task_controller(task_id, body)


@router.delete("/{task_id}")
def delete_task(task_id: str) -> JSONResponse:
    return delete_task_controller(task_id)