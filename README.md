# 💼 Employee Management System

A professional, production-grade RESTful API built with **FastAPI** and **MongoDB**, designed for scalability, clean architecture, and interview excellence.

> ✅ Full CRUD operations  
> ✅ Search by skill  
> ✅ Average salary by department  
> ✅ Pagination & partial updates  
> ✅ Dark-mode Swagger UI with custom branding  
> ✅ Beautiful landing page & responsive UI  
> ✅ Local MongoDB storage with unique ID enforcement  

Perfect for assessments, demos, or portfolio projects.

---

## 🚀 Features

| Feature | Description |
|--------|-------------|
| **✅ CRUD Operations** | Create, read, update, and delete employee records via intuitive endpoints. |
| **🔍 Skill Search** | Find employees by any skill in their array (e.g., `/employees/search?skill=Python`). |
| **📊 Avg Salary by Dept** | Aggregation pipeline returns average salary grouped by department. |
| **📈 Pagination** | Control results with `skip` and `limit` parameters (`/employees?skip=0&limit=10`). |
| **🛠️ Partial Updates** | Update only the fields you send using `PUT /employees/{id}`. |
| **🎨 Professional UI** | Custom dark-theme Swagger UI with logo, clean layout, hover animations, and branded header. |
| **🏠 Welcome Page** | Elegant landing page with call-to-action to API documentation. |
| **🔒 Secure & Validated** | Pydantic validation ensures data integrity. MongoDB index on `employee_id` prevents duplicates. |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python 3.9+ |
| Framework | [FastAPI](https://fastapi.tiangolo.com/) |
| Database | [MongoDB](https://www.mongodb.com/) (Local) |
| Driver | [PyMongo](https://pymongo.readthedocs.io/) |
| Server | [Uvicorn](https://www.uvicorn.org/) |
| UI | Customized Swagger UI v5 with dark theme |
| Auth | JWT-ready architecture (optional extension) |
| Dev Tools | VS Code, MongoDB Compass, Postman |

---

## 📁 Project Structure

fastapi-mongodb-assessment/
├── main.py # FastAPI app entry point with enhanced UI
├── schemas.py # Pydantic models for request/response validation
├── crud.py # MongoDB operations (CRUD, aggregation, search)
├── static/
│ └── logo.png # Your branded employee icon (128x128 PNG)
├── requirements.txt # All Python dependencies
├── start.bat # One-click launcher (Windows)
└── README.md # This file!


---

## ▶️ Setup Instructions

### 1. Install Prerequisites

- ✅ **Python 3.9+** → [Download here](https://www.python.org/downloads/)
- ✅ **MongoDB Community Server 8.0** → [Download here](https://www.mongodb.com/try/download/community)
- ✅ **MongoDB Shell (`mongosh`)** → [Download here](https://www.mongodb.com/try/download/shell)

> 💡 *Ensure both are installed and added to PATH.*

### 2. Create Data Directory

In Command Prompt (**as Administrator**):

```cmd
mkdir C:\data\