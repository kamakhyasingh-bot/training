from bson import ObjectId
from bson.errors import InvalidId
from pymongo import MongoClient

from app.config.settings import MONGODB_DB_NAME, MONGODB_URI

tasks_collection = MongoClient(MONGODB_URI)[MONGODB_DB_NAME]["tasks"]


def format_task(doc: dict) -> dict:
    return {
        "id": str(doc["_id"]),
        "title": doc["title"],
        "description": doc.get("description", ""),
        "completed": bool(doc.get("completed", False)),
    }


def insert_task(task: dict) -> dict:
    result = tasks_collection.insert_one(task)
    saved = tasks_collection.find_one({"_id": result.inserted_id})
    return format_task(saved)


def get_all_tasks() -> list:
    return [format_task(doc) for doc in tasks_collection.find()]


def get_task_by_id(task_id: str):
    try:
        oid = ObjectId(task_id)
    except (InvalidId, TypeError):
        return None

    doc = tasks_collection.find_one({"_id": oid})
    if doc is None:
        return None
    return format_task(doc)


def update_task_by_id(task_id: str, updates: dict):
    try:
        oid = ObjectId(task_id)
    except (InvalidId, TypeError):
        return None

    result = tasks_collection.update_one({"_id": oid}, {"$set": updates})
    if result.matched_count == 0:
        return None

    doc = tasks_collection.find_one({"_id": oid})
    if doc is None:
        return None
    return format_task(doc)


def delete_task_by_id(task_id: str) -> bool:
    try:
        oid = ObjectId(task_id)
    except (InvalidId, TypeError):
        return False

    result = tasks_collection.delete_one({"_id": oid})
    return result.deleted_count == 1