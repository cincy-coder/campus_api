# Campus Assignment Management API

##  Project Overview

The Campus Assignment Management API is a secure RESTful backend system developed using Django and Django REST Framework. It allows students to register, log in, and manage their assignments securely using JWT authentication.

This system ensures that each student can only access their own assignments.

---

# Features

## Authentication

* Student Registration
* Secure Login using JWT
* Password Hashing
* Protected APIs

---

## Assignment Management

Students can:

* Create Assignment
* View Assignments
* Update Assignment
* Delete Assignment

---

# 🛠 Technology Stack

* Backend Framework        :Django 
* API Development          :Django REST Framework   
* Database                 :MySQL          
* Authentication           :JWT    
* API Testing              :Postman       

---

# ⚙ Installation Guide

## Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/campus-assignment-api.git

cd campus-assignment-api
```

---

## Step 2: Create Virtual Environment

```bash
python -m venv venv

venv\Scripts\activate
```

---

## Step 3: Install Requirements

```bash
pip install -r requirements.txt
```

---

## Step 4: Setup Database

Create MySQL database:

```
campus_db
```

Update settings.py

---

## Step 5: Run Migration

```bash
python manage.py makemigrations

python manage.py migrate
```

---

## Step 6: Run Server

```bash
python manage.py runserver
```

Server URL:

```
http://127.0.0.1:8000/
```

---

# Authentication API

---

## Register Student

POST `/api/register/`

### Request

```json
{
"username": "maple",
"email": "maple@gmail.com",
"password": "123456",
"department": "BCA",
"year": 3
}
```

### Response

```json
{
"id": 1,
"username": "maple"
}
```

# Screenshot:

![Student Registration](ScreenShots\registration.png)

---

## Login

POST `/api/login/`

### Response

```json
{
"refresh": "token",
"access": "token"
}
```

# Screenshot:

![Student Login](ScreenShots\login_post.png)

---

# Assignment API

---

## ➕ Create Assignment

POST `/api/assignments/`

Header:

```
Authorization: Bearer token
```

Request:

```json
{
"title": "Python Assignment",
"description": "Django Project",
"subject": "Python",
"status": "Pending"
}
```

# Screenshot:

![Student assignment](ScreenShots\assig.png)

---

##  View Assignments

GET `/api/assignments/`

# Screenshot:

![Student View Assignment](ScreenShots\read.png)

---

## ✏ Update Assignment

PUT `/api/assignments/1/`

# Screenshot:

![Student Update Assignment](ScreenShots\Update.png)

---

##  Delete Assignment

DELETE `/api/assignments/1/`

# Screenshot:

![Student Update Assignment](ScreenShots\delete.png)

---

#  Security Features

* JWT Authentication
* Password Encryption
* User-specific data access

---

#  Postman Collection

File included:

```
Campus_Assignment_API.postman_collection.json
```

---

# 🗄 Database

MySQL database used

Migration files included.

---

#  GitHub Repository Contains

* Source Code
* README
* Postman Collection
* Screenshots
* requirements.txt

---

# Author

Name: Cincy Mary Sebastian

Role: Backend Developer 

---

# Assignment Completion Status

| Requirement    |  Status   |
| -------------- |  ------   |
| Authentication |   Done    |
| JWT            |   Done    |
| CRUD           |   Done    |
| MySQL          |   Done    |
| Postman        |   Done    |
| README         |   Done    |

---

# Conclusion

This project successfully implements a secure Assignment Management API with authentication and full CRUD functionality.

---
