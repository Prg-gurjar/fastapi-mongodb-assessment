# schemas.py
from pydantic import BaseModel, Field
from typing import List, Optional

class EmployeeCreate(BaseModel):
    employee_id: str = Field(..., min_length=1, description="Unique ID for employee")
    name: str = Field(..., min_length=1)
    department: str = Field(..., min_length=1)
    salary: int = Field(..., gt=0)
    joining_date: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")  # YYYY-MM-DD
    skills: List[str]

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    department: Optional[str] = None
    salary: Optional[int] = None
    joining_date: Optional[str] = None
    skills: Optional[List[str]] = None

class EmployeeResponse(EmployeeCreate):
    id: str  # MongoDB ObjectId as string