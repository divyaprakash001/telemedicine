#  Telemedicine Backend API (Django + DRF + JWT + PostgreSQL)

A backend service for a **telemedicine platform** built using Django REST Framework with JWT authentication, PostgreSQL database, WebSocket support for real-time doctor status updates, and Swagger/OpenAPI documentation.

---

##  Features

 User Registration & Login (JWT Authentication)  
 Doctor & Patient Roles with CRUD APIs  
 Appointment Booking & Listing per User  
 WebSocket-based Doctor Online/Offline Status  
 Swagger/OpenAPI Documentation  
 Unit Tests for 2 Endpoints  
 Logging & Error Handling  

---

## 📂 Project Structure

telemedicine/
│── backend/
│ ├── telemedicine/ # Main project settings
│ ├── users/ # Users app
│ ├── appointments/ # Appointments app
│ ├── websocket/ # for realtime status update
│ ├── .env
│ ├── .env.sample
│ ├── .gitignore
│ ├── manage.py
│ ├── requirements.txt
│ ├── schema.json
│ ├── telemedicine.log
└── README.md

---

## ⚙️ Setup Instructions

### 1.  Clone the Repository
```bash
git clone https://github.com/yourusername/telemedicine-backend.git
cd telemedicine/backend
2.  Create & Activate Virtual Environment

python -m venv env
source env/bin/activate  # Linux/Mac
env\Scripts\activate     # Windows
3. Install Dependencies
pip install -r requirements.txt
4 Configure PostgreSQL
Create a PostgreSQL database:

CREATE DATABASE telemedicine;
Update backend/telemedicine/settings.py:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'telemedicine',
        'USER': 'yourusername',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': port,
    }
}


5. Run Migrations
python manage.py makemigrations
python manage.py migrate

6. Create Superuser
python manage.py createsuperuser

7. Run Server
python manage.py runserver

API will be available at  http://127.0.0.1:8000/api/

 Authentication (JWT)
Register User
POST /api/users/


{
  "username": "john",
  "email": "john@example.com",
  "password": "1234",
  "role": "doctor"
}

Login
POST /api/token/


{
  "username": "john",
  "password": "1234"
}

Response:
{
  "refresh": "xxxx",
  "access": "yyyy",
}

Use Authorization: Bearer <access_token> for protected endpoints.

 Appointments API
List Appointments (Doctor/Patient)
GET /api/appointments/

Create Appointment
POST /api/appointments/

{
  "doctor": 1,
  "status": "Active"
}

 Real-time Doctor Status (WebSocket)
Connect via WebSocket:

ws://127.0.0.1:8000/ws/doctor-status/<doctor_id>/
Send status update:

{ "status": "online" }

 API Documentation
Swagger UI at http://127.0.0.1:8000/api/schema/swagger-ui/

OpenAPI Schema at http://127.0.0.1:8000/api/schema/

 Running Tests
python manage.py test

 Logging
All API logs are stored in telemedicine.log

Postman Collection
Import the provided postman_collection.json file to test APIs.