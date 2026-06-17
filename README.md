# codecrafthub
Here’s a clean, developer‑friendly **README.md** you can drop straight into your project. It explains setup, structure, endpoints, and testing in a way that makes your API easy for anyone to understand.

---

# 📘 Courses API — README

A simple Flask-based REST API for managing courses.  
This project demonstrates CRUD operations using a JSON file as lightweight storage.  
It’s ideal for learning Flask fundamentals, building small tools, or prototyping.

---

## 🚀 Features

- Create, read, update, and delete courses  
- JSON file storage (no database required)  
- Input validation (dates, statuses, required fields)  
- Modular architecture using Flask Blueprints  
- Easy to run and test locally  

---

## 📂 Project Structure

```
project/
│
├── app.py               # Main application entry point
├── courses.py           # Courses blueprint (all routes)
├── data/
│   └── courses.json     # Auto-created storage file
└── README.md
```

---

## 🛠️ Requirements

- Python 3.8+
- Flask

Install dependencies:

```bash
pip install flask
```

---

## ▶️ Running the Application

From the project root:

```bash
python app.py
```

The server starts at:

```
http://127.0.0.1:5000
```

---

## 📡 API Endpoints

### **GET /courses/**
Retrieve all courses.

**Response example:**
```json
[
  {
    "id": 1,
    "name": "Python Basics",
    "description": "Intro course",
    "target_completion_date": "2025-01-10",
    "status": "Not Started"
  }
]
```

---

### **POST /courses/**
Create a new course.

**Body:**
```json
{
  "name": "Python Basics",
  "description": "Intro course",
  "target_completion_date": "2025-01-10",
  "status": "Not Started"
}
```

**Validation rules:**
- `name` is required  
- `target_completion_date` must be `YYYY-MM-DD`  
- `status` must be one of:  
  - Not Started  
  - In Progress  
  - Completed  

---

### **GET /courses/<id>**
Retrieve a single course by ID.

---

### **PUT /courses/<id>**
Update any field of a course.

**Example:**
```json
{
  "status": "In Progress"
}
```

---

### **DELETE /courses/<id>**
Delete a course.

---

## 🧪 Testing with curl

### Create a course
```bash
curl -X POST http://127.0.0.1:5000/courses \
  -H "Content-Type: application/json" \
  -d '{"name":"Python Basics","target_completion_date":"2025-01-10"}'
```

### List courses
```bash
curl http://127.0.0.1:5000/courses
```

### Update a course
```bash
curl -X PUT http://127.0.0.1:5000/courses/1 \
  -H "Content-Type: application/json" \
  -d '{"status":"Completed"}'
```

### Delete a course
```bash
curl -X DELETE http://127.0.0.1:5000/courses/1
```

---

## 📦 Storage

The API stores data in:

```
data/courses.json
```

This file is automatically created on first run.

---

## 🧱 Extending the Project

You can easily add:

- Authentication  
- Database support (SQLite, PostgreSQL, etc.)  
- Additional blueprints (users, auth, admin)  
- Swagger/OpenAPI documentation  
- Docker containerization  

If you want, I can generate any of these for you.

---

If you'd like, I can also generate a **professional GitHub‑ready README** with badges, screenshots, and installation instructions.
