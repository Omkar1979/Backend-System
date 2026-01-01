# Task Manager API - Production-Ready Django REST Framework Backend

A scalable REST API built with Django and Django REST Framework, featuring JWT authentication, role-based access control, and a minimal HTML frontend.

## 🎯 Features

- **JWT Authentication**: Secure token-based authentication using SimpleJWT
- **Role-Based Access Control**: Custom permissions for users and admins
- **Task CRUD Operations**: Full Create, Read, Update, Delete functionality
- **Swagger Documentation**: Interactive API documentation using drf-yasg
- **Modern Frontend**: Clean HTML templates with vanilla JavaScript
- **Production-Ready**: Follows Django best practices and security guidelines

## 🧱 Tech Stack

- **Django 4.2.7**: Web framework
- **Django REST Framework 3.14.0**: REST API framework
- **SimpleJWT 5.3.0**: JWT authentication
- **PostgreSQL**: Production database (SQLite for local dev)
- **drf-yasg 1.21.7**: Swagger/OpenAPI documentation
- **HTML + Vanilla JavaScript**: Frontend (no React)

## 📦 Project Structure

```
project/
├── accounts/          # User authentication app
│   ├── models.py      # Custom User model
│   ├── serializers.py # User serializers
│   ├── views.py       # Auth views (register, login)
│   └── urls.py        # Auth URLs
├── tasks/             # Task management app
│   ├── models.py      # Task model
│   ├── serializers.py # Task serializers
│   ├── views.py       # Task CRUD views
│   ├── permissions.py # Custom permissions
│   └── urls.py        # Task URLs
├── core/              # Project settings
│   ├── settings.py    # Django settings
│   ├── urls.py        # Root URL configuration
│   └── exceptions.py  # Custom exception handler
├── templates/         # HTML templates
│   ├── register.html  # Registration page
│   ├── login.html     # Login page
│   └── dashboard.html # Task dashboard
├── static/            # Static files (CSS, JS)
├── manage.py          # Django management script
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8+
- PostgreSQL (optional, SQLite works for local dev)
- pip (Python package manager)

### Installation

1. **Clone the repository** (or navigate to project directory)

```bash
cd My_APIs
```

2. **Create a virtual environment**

```bash
python -m venv venv
```

3. **Activate the virtual environment**

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

4. **Install dependencies**

```bash
pip install -r requirements.txt
```

5. **Create environment file**

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=taskmanager_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

**For SQLite (local development):**

You can skip database configuration and use SQLite by uncommenting the SQLite database configuration in `core/settings.py`.

6. **Run migrations**

```bash
python manage.py makemigrations
python manage.py migrate
```

7. **Create a superuser (optional)**

```bash
python manage.py createsuperuser
```

8. **Run the development server**

```bash
python manage.py runserver
```

The application will be available at:
- **Frontend**: http://localhost:8000/
- **API**: http://localhost:8000/api/v1/
- **Swagger Docs**: http://localhost:8000/swagger/
- **Admin Panel**: http://localhost:8000/admin/

## 🔐 Authentication & Authorization

### User Roles

- **User**: Can create, read, and update their own tasks. Cannot delete tasks.
- **Admin**: Full access including delete operations on all tasks.

### API Endpoints

#### Authentication

- `POST /api/v1/auth/register/` - Register a new user
- `POST /api/v1/auth/login/` - Login and get JWT tokens
- `GET /api/v1/auth/profile/` - Get current user profile (requires authentication)

#### Tasks

- `POST /api/v1/tasks/` - Create a new task (authenticated users)
- `GET /api/v1/tasks/` - List all tasks (filtered by user role)
- `GET /api/v1/tasks/<id>/` - Get a specific task
- `PUT /api/v1/tasks/<id>/` - Update a task (owner or admin)
- `DELETE /api/v1/tasks/<id>/` - Delete a task (admin only)

### JWT Token Usage

After login/registration, you'll receive:
```json
{
  "user": {...},
  "tokens": {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
}
```

Include the access token in API requests:
```
Authorization: Bearer <access_token>
```

## 📘 API Documentation

Interactive Swagger documentation is available at:
- **Swagger UI**: http://localhost:8000/swagger/
- **ReDoc**: http://localhost:8000/redoc/

## 🌐 Frontend Pages

### Register Page (`/`)
- User registration form
- Email, username, password, role selection
- Automatic redirect to dashboard after registration

### Login Page (`/login/`)
- User login form
- Email and password authentication
- JWT tokens stored in localStorage

### Dashboard (`/dashboard/`)
- Task creation form
- List of all tasks (filtered by user role)
- Edit and delete functionality
- User profile display

## 🔒 Security Best Practices

- ✅ JWT token-based authentication
- ✅ Password hashing using Django's default PBKDF2
- ✅ Role-based access control
- ✅ Input validation via DRF serializers
- ✅ CORS configuration
- ✅ Environment variables for secrets
- ✅ Custom exception handling
- ✅ Token expiry handling (1 hour access, 7 days refresh)

## 🚀 Scalability Notes

This application is designed with scalability in mind:

### 1. **Modular Architecture**
- Separate Django apps (`accounts`, `tasks`)
- Clear separation of concerns
- Easy to add new features

### 2. **Stateless Authentication**
- JWT tokens enable stateless authentication
- No server-side session storage required
- Perfect for horizontal scaling

### 3. **Database Optimization**
- Indexed fields for common queries
- Efficient ForeignKey relationships
- Ready for database replication

### 4. **Dockerization Ready**
The project structure supports easy containerization:
```dockerfile
# Example Dockerfile structure
FROM python:3.11
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "core.wsgi:application"]
```

### 5. **Redis Caching Ready**
The application can easily integrate Redis for:
- Session caching
- API response caching
- Rate limiting

Add to `settings.py`:
```python
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### 6. **Load Balancer Compatible**
- Stateless design allows multiple instances
- Database connection pooling ready
- Session-independent authentication

### 7. **Production Deployment Checklist**

- [ ] Set `DEBUG=False` in production
- [ ] Use strong `SECRET_KEY` from environment
- [ ] Configure proper `ALLOWED_HOSTS`
- [ ] Set up PostgreSQL database
- [ ] Configure static files serving (WhiteNoise/nginx)
- [ ] Set up SSL/HTTPS
- [ ] Configure CORS for production domains
- [ ] Set up logging
- [ ] Configure email backend
- [ ] Use environment variables for all secrets
- [ ] Set up monitoring and error tracking

## 🧪 Testing

To test the API endpoints:

1. **Register a user:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "testuser",
    "password": "testpass123",
    "password2": "testpass123",
    "role": "user"
  }'
```

2. **Login:**
```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "testpass123"
  }'
```

3. **Create a task:**
```bash
curl -X POST http://localhost:8000/api/v1/tasks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <access_token>" \
  -d '{
    "title": "My First Task",
    "description": "Task description",
    "status": "pending"
  }'
```

## 📝 Environment Variables

Create a `.env` file with the following variables:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=taskmanager_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```



## 👤 Author

Omkar

---

**Note**: This is a production-ready template. Make sure to:
- Change the `SECRET_KEY` in production
- Use environment variables for all sensitive data
- Configure proper database settings
- Set up SSL/HTTPS for production
- Review and adjust CORS settings
- Set up proper logging and monitoring

