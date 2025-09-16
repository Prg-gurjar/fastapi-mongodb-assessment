# # main.py
# from fastapi import FastAPI, Query, HTTPException
# from fastapi.openapi.docs import get_swagger_ui_html
# from fastapi.openapi.utils import get_openapi
# from fastapi.staticfiles import StaticFiles
# from fastapi.responses import HTMLResponse
# import os
# from typing import List, Optional
# from schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse
# from crud import (
#     create_employee,
#     get_employee_by_id,
#     update_employee,
#     delete_employee,
#     get_employees_by_department,
#     get_avg_salary_by_department,
#     search_employees_by_skill
# )

# # Create static folder for logo
# os.makedirs("static", exist_ok=True)

# app = FastAPI(
#     title="💼 Employee Management System",
#     description="""
#     A robust RESTful API for managing employee records using FastAPI and MongoDB.

#     🔹 Full CRUD operations  
#     🔹 Search employees by skill  
#     🔹 Average salary by department  
#     🔹 Pagination & partial updates  
#     🔹 Real-time data validation with Pydantic  
#     🔹 Local MongoDB storage with unique ID enforcement

#     Built for scalability and interview-ready demonstrations.
#     """,
#     version="1.0.0",
#     contact={
#         "name": "Your Name",
#         "url": "https://linkedin.com/in/yourprofile",
#         "email": "your.email@example.com",
#     },
#     license_info={
#         "name": "MIT License",
#         "url": "https://opensource.org/licenses/MIT",
#     },
#     docs_url="/docs",
#     redoc_url=None,
# )

# # Mount static files for logo
# app.mount("/static", StaticFiles(directory="static"), name="static")

# # Inject custom logo into OpenAPI spec
# @app.get("/openapi.json", include_in_schema=False)
# async def get_openapi_json():
#     openapi = app.openapi()
#     openapi["info"]["x-logo"] = {
#         "url": "/static/logo.png",
#         "altText": "Employee Management System",
#         "backgroundColor": "#ffffff"
#     }
#     return openapi

# # Custom Swagger UI with dark theme
# @app.get("/docs", include_in_schema=False)
# def custom_swagger_ui_html():
#     return get_swagger_ui_html(
#         openapi_url=app.openapi_url,
#         title=app.title + " - Enhanced UI",
#         swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
#         swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
#         swagger_ui_parameters={
#             "theme": "dark",
#             "displayOperationId": True,
#             "defaultModelsExpandDepth": 1,
#             "defaultModelExpandDepth": 1,
#             "tryItOutEnabled": True,
#             "syntaxHighlight.theme": "obsidian",
#         }
#     )

# # Homepage
# @app.get("/", response_class=HTMLResponse)
# async def home():
#     return """
#     <!DOCTYPE html>
#     <html lang="en">
#     <head>
#         <meta charset="UTF-8">
#         <title>💼 Employee Management System</title>
#         <style>
#             body { 
#                 font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
#                 background: #121212; 
#                 color: #e0e0e0; 
#                 text-align: center; 
#                 padding: 100px;
#                 margin: 0;
#             }
#             h1 { color: #00c7b7; font-weight: 600; }
#             p { font-size: 1.2rem; margin-bottom: 40px; }
#             .btn { 
#                 background: #00c7b7; 
#                 color: white; 
#                 padding: 14px 32px; 
#                 border: none; 
#                 border-radius: 8px; 
#                 text-decoration: none; 
#                 font-weight: bold; 
#                 font-size: 1.1rem;
#                 display: inline-block;
#                 transition: background 0.3s ease;
#             }
#             .btn:hover { background: #00a99e; }
#             .logo { width: 120px; margin-bottom: 30px; }
#         </style>
#     </head>
#     <body>
#         <img class="logo" src="/static/logo.png" alt="Employee Management System">
#         <h1>💼 Employee Management System</h1>
#         <p>Powered by FastAPI + MongoDB</p>
#         <a href="/docs" class="btn">Explore API Documentation →</a>
#     </body>
#     </html>
#     """

# # API Endpoints
# @app.post("/employees", response_model=EmployeeResponse, status_code=201)
# def create_employee_endpoint(employee: EmployeeCreate):
#     try:
#         return create_employee(employee)
#     except ValueError as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @app.get("/employees/{employee_id}", response_model=EmployeeResponse)
# def get_employee(employee_id: str):
#     employee = get_employee_by_id(employee_id)
#     if not employee:
#         raise HTTPException(status_code=404, detail="Employee not found")
#     return employee

# @app.put("/employees/{employee_id}", response_model=EmployeeResponse)
# def update_employee_endpoint(employee_id: str, update_data: EmployeeUpdate):
#     updated = update_employee(employee_id, update_data)
#     if not updated:
#         raise HTTPException(status_code=404, detail="Employee not found")
#     return updated

# @app.delete("/employees/{employee_id}")
# def delete_employee_endpoint(employee_id: str):
#     success = delete_employee(employee_id)
#     if not success:
#         raise HTTPException(status_code=404, detail="Employee not found")
#     return {"message": "Employee deleted successfully"}

# @app.get("/employees", response_model=List[EmployeeResponse])
# def list_employees_by_department(
#     department: Optional[str] = Query(None),
#     skip: int = Query(0, ge=0),
#     limit: int = Query(10, ge=1, le=100)
# ):
#     query = {}
#     if department:
#         query["department"] = department
#     cursor = collection.find(query).sort("joining_date", -1).skip(skip).limit(limit)
#     employees = []
#     for doc in cursor:
#         doc["id"] = str(doc.pop("_id"))
#         employees.append(doc)
#     return employees

# @app.get("/employees/avg-salary", response_model=List[dict])
# def get_average_salary_by_department():
#     return get_avg_salary_by_department()

# @app.get("/employees/search")
# def search_employees_by_skill_endpoint(skill: str = Query(..., min_length=1)):
#     employees = search_employees_by_skill(skill)
#     if not employees:
#         raise HTTPException(status_code=404, detail=f"No employees found with skill '{skill}'")
#     return employees

from fastapi import FastAPI, Query, HTTPException
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware  # <-- Added!
import os
from typing import List, Optional
from schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from crud import (
    create_employee,
    get_employee_by_id,
    update_employee,
    delete_employee,
    get_employees_by_department,
    get_avg_salary_by_department,
    search_employees_by_skill
)

# Initialize MongoDB connection in main.py
from pymongo import MongoClient
import os

# MongoDB connection
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["assessment_db"]
collection = db["employees"]  # ✅ Define collection here

from pymongo import MongoClient

# Initialize MongoDB client and collection
mongo_client = MongoClient("mongodb://localhost:27017")
db = mongo_client["employee_db"]
collection = db["employees"]

# Create static folder for logo
os.makedirs("static", exist_ok=True)

app = FastAPI(
    title="💼 Employee Management System",
    description="""
    A robust RESTful API for managing employee records using FastAPI and MongoDB.

    🔹 Full CRUD operations  
    🔹 Search employees by skill  
    🔹 Average salary by department  
    🔹 Pagination & partial updates  
    🔹 Real-time data validation with Pydantic  
    🔹 Local MongoDB storage with unique ID enforcement

    Built for scalability and interview-ready demonstrations.
    """,
    version="1.0.0",
    contact={
        "name": "Your Name",
        "url": "https://linkedin.com/in/yourprofile",
        "email": "your.email@example.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    docs_url="/docs",
    redoc_url=None,
)

# Enable CORS (optional but recommended for frontend integration)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for logo
app.mount("/static", StaticFiles(directory="static"), name="static")

# Inject custom logo into OpenAPI spec
@app.get("/openapi.json", include_in_schema=False)
async def get_openapi_json():
    openapi = app.openapi()
    openapi["info"]["x-logo"] = {
        "url": "/static/logo.png",
        "altText": "Employee Management System",
        "backgroundColor": "#ffffff"
    }
    return openapi

# Custom Swagger UI with dark theme and enhanced UX
@app.get("/docs", include_in_schema=False)
def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title=app.title + " - Enhanced UI",
        swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
        swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
        swagger_ui_parameters={
            "theme": "dark",
            "displayOperationId": True,
            "defaultModelsExpandDepth": 1,
            "defaultModelExpandDepth": 1,
            "tryItOutEnabled": True,
            "syntaxHighlight.theme": "obsidian",
            "deepLinking": True,
            "showExtensions": True,
        }
    )

# Homepage with beautiful landing page
@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>💼 Employee Management System</title>
        <style>
            body { 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                background: #121212; 
                color: #e0e0e0; 
                text-align: center; 
                padding: 100px;
                margin: 0;
            }
            h1 { 
                color: #00c7b7; 
                font-weight: 600; 
                letter-spacing: -0.5px;
            }
            p { 
                font-size: 1.2rem; 
                margin-bottom: 40px; 
                color: #a0a0a0;
                line-height: 1.6;
            }
            .btn { 
                background: #00c7b7; 
                color: white; 
                padding: 14px 32px; 
                border: none; 
                border-radius: 8px; 
                text-decoration: none; 
                font-weight: bold; 
                font-size: 1.1rem;
                display: inline-block;
                transition: background 0.3s ease, transform 0.2s ease;
                box-shadow: 0 4px 12px rgba(0, 199, 183, 0.3);
            }
            .btn:hover { 
                background: #00a99e; 
                transform: translateY(-2px);
            }
            .logo { 
                width: 120px; 
                margin-bottom: 30px; 
                filter: brightness(1.1);
            }
        </style>
    </head>
    <body>
        <img class="logo" src="/static/logo.png" alt="Employee Management System">
        <h1>💼 Employee Management System</h1>
        <p>Powered by FastAPI + MongoDB — Clean, Scalable</p>
        <a href="/docs" class="btn">Explore API Documentation →</a>
    </body>
    </html>
    """
# API Endpoints
@app.post("/employees", response_model=EmployeeResponse, status_code=201)
def create_employee_endpoint(employee: EmployeeCreate):
    try:
        return create_employee(employee)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: str):
    employee = get_employee_by_id(employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

@app.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee_endpoint(employee_id: str, update_data: EmployeeUpdate):
    updated = update_employee(employee_id, update_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated

@app.delete("/employees/{employee_id}")
def delete_employee_endpoint(employee_id: str):
    success = delete_employee(employee_id)
    if not success:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted successfully"}

@app.get("/employees", response_model=List[EmployeeResponse])
def list_employees_by_department(
    department: Optional[str] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    query = {}
    if department:
        query["department"] = department
    cursor = collection.find(query).sort("joining_date", -1).skip(skip).limit(limit)
    employees = []
    for doc in cursor:
        doc["id"] = str(doc.pop("_id"))
        employees.append(doc)
    return employees

@app.get("/employees/avg-salary", response_model=List[dict])
def get_average_salary_by_department():
    return get_avg_salary_by_department()

@app.get("/employees/search")
def search_employees_by_skill_endpoint(skill: str = Query(..., min_length=1)):
    employees = search_employees_by_skill(skill)
    if not employees:
        raise HTTPException(status_code=404, detail=f"No employees found with skill '{skill}'")
    return employees