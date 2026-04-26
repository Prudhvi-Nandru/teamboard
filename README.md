# TeamBoard Backend API

## Project Overview

TeamBoard is an AI-powered Knowledge Base backend platform developed using Django REST Framework.

The platform allows companies to:

* Register and receive API credentials
* Authenticate using JWT tokens
* Query a technical knowledge base
* Track API usage
* Access platform analytics through admin APIs

This project demonstrates important backend concepts such as:

* JWT Authentication
* Signals
* Query Logging
* Atomic Transactions
* Custom Permissions
* ORM Aggregations
* REST API Development

---

# Features

## Authentication

* Company Registration
* Company Login
* JWT Access Token Generation
* Auto-generated API Key

---

## Knowledge Base APIs

* Search KB entries using keywords
* Case-insensitive search support
* Query logging
* Result tracking

---

## Admin Analytics

* Total platform query count
* Active company count
* Top searched keywords
* Admin-only protected endpoint

---

# Tech Stack

* Python
* Django
* Django REST Framework
* SimpleJWT
* SQLite (Development Environment)
* python-dotenv

---

# Project Structure

```text
teamboard/
│
├── core/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── signals.py
│   ├── permissions.py
│   ├── views.py
│   ├── urls.py
│
├── teamboard/
│   ├── settings.py
│   ├── urls.py
│
├── .env
├── requirements.txt
├── manage.py
└── README.md
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/Prudhvi-Nandru/teamboard.git
cd teamboard
```

---

# 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate virtual environment:

```bash
source venv/Scripts/activate
```

---

# 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 4. Create .env File

Create a `.env` file in the project root directory.

```env
SECRET_KEY=django-secret-key
DEBUG=True
```

---

# 5. Apply Migrations

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

# 6. Create Superuser

```bash
python manage.py createsuperuser
```

---

# 7. Run Development Server

```bash
python manage.py runserver
```

---

# Application URLs

## Admin Panel

```text
http://127.0.0.1:8000/admin/
```

---

# API Endpoints

## Register API

### POST

```text
/api/auth/register/
```

### Request Body

```json
{
  "username": "acmecorp",
  "password": "securepass123",
  "company_name": "Acme Corp",
  "email": "dev@acmecorp.com"
}
```

---

## Login API

### POST

```text
/api/auth/login/
```

### Request Body

```json
{
  "username": "acmecorp",
  "password": "securepass123"
}
```

---

## Query Knowledge Base API

### POST

```text
/api/kb/query/
```

### Headers

```text
Authorization: Bearer access_token
```

### Request Body

```json
{
  "search": "select_related"
}
```

---

## Usage Summary API

### GET

```text
/api/admin/usage-summary/
```

### Headers

```text
Authorization: Bearer access_token
```

---

# Knowledge Base Seeding

Knowledge Base entries can be added using:

* Django Admin Panel
* Django Shell

Example topics:

* JWT Authentication
* select_related
* transaction.atomic
* Q objects
* Django ORM
* REST APIs

---

# Important Backend Concepts Implemented

## Signals

Automatically creates:

* Company profile
* API key

whenever a new user registers.

---

## JWT Authentication

Implemented using:

* djangorestframework-simplejwt

---

## transaction.atomic()

Ensures:

* KB search
* QueryLog creation

occur atomically.

---

## Q Objects

Used for OR-based keyword searching.

---

## Custom Permissions

Custom `IsAdminUser` permission implemented using:

```python
request.user.company.role
```

---

# Postman Collection

The submission includes a Postman collection containing:

* Register API
* Login API
* KB Query API
* Admin Usage Summary API
* Authentication scenarios
* Validation scenarios

---

# Environment Note

The original assignment specification requested:

* PostgreSQL
* Docker configuration

However, Docker and PostgreSQL were not supported in the local machine environment used during development.

To ensure the backend functionality could still be fully implemented and tested, SQLite was used during development.

The backend architecture, ORM implementation, authentication flow, signals, permissions, and API behavior remain compatible with PostgreSQL and can be migrated easily by updating the DATABASES configuration in `settings.py`.

---

# Assignment Requirements Covered

* Django REST Framework backend
* JWT Authentication
* Company registration and login
* API key generation
* Signals
* Query logging
* Admin analytics
* Custom permissions
* Transaction handling
* Postman testing
* Environment variable usage

---

# Author

Prudhvi Nandru
GitHub: https://github.com/Prudhvi-Nandru/teamboard
