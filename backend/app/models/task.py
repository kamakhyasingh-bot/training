from bson import ObjectId
from bson.errors import InvalidId
from pymongo import MongoClient, ReturnDocument

from app.config.settings import MONGODB_URI

tasks_collection = MongoClient(MONGODB_URI)["task"]["tasks"]


def to_object_id(task_id: str):
    try:
        return ObjectId(task_id)
    except InvalidId:
        return None


def format_task(doc: dict) -> dict:
    return {
        "id": str(doc["_id"]),
        "title": doc["title"],
        "description": doc.get("description", ""),
        "completed": bool(doc.get("completed", False)),
    }


def insert_task(task: dict) -> dict:
    tasks_collection.insert_one(task)
    return format_task(task)


def get_all_tasks() -> list:
    return [format_task(doc) for doc in tasks_collection.find()]


def get_task_by_id(task_id: str):
    oid = to_object_id(task_id)
    doc = tasks_collection.find_one({"_id": oid}) if oid else None
    return format_task(doc) if doc else None


def update_task_by_id(task_id: str, updates: dict): 
    oid = to_object_id(task_id)
    if not oid:
        return None

    doc = tasks_collection.find_one_and_update(
        {"_id": oid},
        {"$set": updates},
        return_document=ReturnDocument.AFTER,
    )
    return format_task(doc) if doc else None


def delete_task_by_id(task_id: str) -> bool:
    oid = to_object_id(task_id)
    if not oid:
        return False

    return tasks_collection.delete_one({"_id": oid}).deleted_count == 1