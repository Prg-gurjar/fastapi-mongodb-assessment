# crud.py
from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError
from bson import ObjectId
from typing import List, Optional
from schemas import EmployeeCreate, EmployeeUpdate
import os

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["assessment_db"]
collection = db["employees"]
# BONUS: Create unique index on employee_id (prevents duplicates)
collection.create_index("employee_id", unique=True)

def create_employee(employee: EmployeeCreate):
    try:
        result = collection.insert_one(employee.model_dump())
        employee_dict = employee.model_dump()
        employee_dict["id"] = str(result.inserted_id)
        return employee_dict
    except DuplicateKeyError:
        raise ValueError(f"Employee with ID {employee.employee_id} already exists")

def get_employee_by_id(employee_id: str):
    doc = collection.find_one({"employee_id": employee_id})
    if doc:
        doc["id"] = str(doc.pop("_id"))
        return doc
    return None

def update_employee(employee_id: str, update_data: EmployeeUpdate):
    update_dict = update_data.model_dump(exclude_unset=True)  # Only update provided fields
    if not update_dict:
        return None
    result = collection.update_one({"employee_id": employee_id}, {"$set": update_dict})
    if result.matched_count == 0:
        return None
    return get_employee_by_id(employee_id)

def delete_employee(employee_id: str):
    result = collection.delete_one({"employee_id": employee_id})
    return result.deleted_count > 0

def get_employees_by_department(department: str):
    cursor = collection.find({"department": department}).sort("joining_date", -1)  # Newest first
    employees = []
    for doc in cursor:
        doc["id"] = str(doc.pop("_id"))
        employees.append(doc)
    return employees

def get_avg_salary_by_department():
    pipeline = [
        {"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}},
        {"$project": {"_id": 0, "department": "$_id", "avg_salary": {"$round": ["$avg_salary", 2]}}},
        {"$sort": {"department": 1}}
    ]
    return list(collection.aggregate(pipeline))

def search_employees_by_skill(skill: str):
    cursor = collection.find({"skills": skill})
    employees = []
    for doc in cursor:
        doc["id"] = str(doc.pop("_id"))
        employees.append(doc)
    return employees