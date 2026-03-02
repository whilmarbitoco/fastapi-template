# FastAPI Microservice Template

A production-ready FastAPI template with clean architecture, designed for scalability and microservice extraction.

## Features

- ✅ **Clean Architecture** - Layered design (Routes → Services → Repositories)
- ✅ **Dependency Injection** - Native FastAPI DI pattern
- ✅ **JWT Authentication** - Access & refresh tokens with httpOnly cookies
- ✅ **Role-Based Access Control (RBAC)** - Admin and user roles
- ✅ **Database Migrations** - Alembic for schema management
- ✅ **Exception Handling** - Centralized error handling
- ✅ **Microservice Ready** - Feature-based structure for easy extraction
- ✅ **Type Safety** - Full Pydantic validation

## Tech Stack

- **FastAPI** - Modern async web framework
- **SQLAlchemy** - ORM with async support
- **Alembic** - Database migrations
- **Pydantic** - Data validation
- **JWT** - Token-based authentication
- **Argon2** - Password hashing
- **Neon/PostgreSQL** - Serverless database

## Project Structure

```
app/
├── core/
│   ├── database/          # Database engine & models
│   ├── exceptions/        # Custom exceptions & handlers
│   ├── auth.py           # JWT utilities
│   ├── rbac.py           # Role-based access control
│   └── config.py         # Environment configuration
├── modules/
│   ├── auth/             # Auth business logic
│   ├── todo/             # Todo feature
│   └── user/             # User feature
├── routes/
│   ├── auth/
│   │   ├── dependencies.py
│   │   └── route.py
│   ├── todo/
│   │   ├── dependencies.py
│   │   └── route.py
│   └── user/
│       └── dependencies.py
└── main.py               # Application entry point
```

## Getting Started

### Prerequisites

- Python 3.11+
- Poetry (recommended) or pip

### Installation

1. Clone the repository

```bash
git clone https://github.com/whilmarbitoco/fastapi-template.git
cd fastapi-template-api
```

2. Install dependencies

```bash
poetry install
# or
pip install -r requirements.txt
```

3. Configure environment

```bash
cp .env.sample .env
# Edit .env with your configuration
```

Required environment variables:

```env
# For local development with SQLite
DATABASE_URL=sqlite:///./test.db

# For production with Neon PostgreSQL
DATABASE_URL=postgresql://user:password@ep-xxx.neon.tech/dbname?sslmode=require

SECRET_KEY=your-secret-key-here
ENVIRONMENT=development
ALGORITHM=HS256
```

4. Run migrations

```bash
alembic upgrade head
```

5. Start the server

```bash
uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`

## API Documentation

Interactive API docs available at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Authentication

### Register

```bash
POST /api/v1/auth/register
{
  "email": "user@example.com",
  "password": "securepassword",
  "username": "johndoe",
  "role": "user"
}
```

### Login

```bash
POST /api/v1/auth/login
{
  "email": "user@example.com",
  "password": "securepassword"
}
```

### Refresh Token

```bash
POST /api/v1/auth/refresh
# Refresh token sent via httpOnly cookie
```

### Logout

```bash
POST /api/v1/auth/logout
```

## Role-Based Access Control

Protect routes with role requirements:

```python
from fastapi import Depends
from app.core.rbac import require_admin, require_role, require_user

# Admin only
@router.get("/admin")
def admin_route(auth: tuple = Depends(require_admin)):
    email, role = auth
    return {"message": "Admin access"}

# Multiple roles
@router.get("/protected")
def protected_route(auth: tuple = Depends(require_role("user", "admin"))):
    email, role = auth
    return {"user": email}

# Any authenticated user
@router.get("/profile")
def profile(auth: tuple = Depends(require_user)):
    email, role = auth
    return {"email": email, "role": role}
```

## Adding New Features

### 1. Create Module Structure

```
app/modules/feature/
├── repository.py
├── service.py
└── schema.py
```

### 2. Create Route Structure

```
app/routes/feature/
├── dependencies.py
└── route.py
```

### 3. Implement Repository

```python
from sqlalchemy.orm import Session

class FeatureRepository:
    def __init__(self, db: Session):
        self.db = db
```

### 4. Implement Service

```python
class FeatureService:
    def __init__(self, feature_repository: FeatureRepository):
        self.feature_repository = feature_repository
```

### 5. Create Dependencies

```python
from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.container import get_db

def get_feature_repository(db: Session = Depends(get_db)):
    return FeatureRepository(db)

def get_feature_service(
    feature_repository: FeatureRepository = Depends(get_feature_repository),
):
    return FeatureService(feature_repository)
```

### 6. Create Routes

```python
from fastapi import APIRouter, Depends

router = APIRouter(prefix="/features", tags=["features"])

@router.get("/")
def list_features(service: FeatureService = Depends(get_feature_service)):
    return service.get_all()
```

### 7. Register Router

```python
# app/main.py
from app.routes.feature.route import router as feature_router

app.include_router(feature_router, prefix="/api/v1")
```

## Database Migrations

Create a new migration:

```bash
alembic revision --autogenerate -m "description"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback:

```bash
alembic downgrade -1
```

## Microservice Extraction

This template is designed for easy microservice extraction:

1. **Identify the feature** (e.g., `auth`, `todo`, `user`)
2. **Copy the module** to a new service
3. **Copy the routes** to the new service
4. **Update main.py** to only include relevant routers
5. **Extract shared code** to a common library

Example:

```python
# auth-service/main.py
from app.routes.auth.route import router as auth_router

app.include_router(auth_router, prefix="/api/v1")
```

## Exception Handling

Custom exceptions available:

- `BadRequest` (400)
- `Unauthorized` (401)
- `Forbidden` (403)
- `NotFound` (404)
- `Conflict` (409)
- `UnprocessableEntity` (422)
- `InternalServerError` (500)
- `ServiceUnavailable` (503)

Usage:

```python
from app.core.exceptions import NotFound, Unauthorized

if not user:
    raise NotFound("User not found")

if not valid:
    raise Unauthorized("Invalid credentials")
```

## Deployment

### Cloudflare DNS + Proxy (Simplest)

1. **Deploy to EC2:**

```bash
git clone https://github.com/whilmarbitoco/fastapi-template.git
cd fastapi-template-api
cp .env.sample .env
# Edit .env with production values
docker-compose up -d
```

2. **EC2 Security Group:**
   - Allow inbound: Port 80 from 0.0.0.0/0

3. **Cloudflare DNS:**
   - Add A record: `api.yourdomain.com` → `YOUR_EC2_PUBLIC_IP`
   - Enable **Proxy** (orange cloud icon)
   - SSL/TLS mode: **Full**

4. **Done!** Access at `https://api.yourdomain.com`

**Benefits:**

- ✅ Free SSL certificate
- ✅ DDoS protection
- ✅ CDN caching (if needed)
- ✅ Simple setup

### Docker Deployment

1. Build the image

```bash
docker build -t fastapi-template .
```

2. Run with docker-compose

```bash
docker-compose up -d
```

3. View logs

```bash
docker-compose logs -f
```

4. Stop the service

```bash
docker-compose down
```

### AWS EC2 Deployment

1. Install Docker on EC2

```bash
sudo yum update -y
sudo yum install docker -y
sudo service docker start
sudo usermod -a -G docker ec2-user
```

2. Install Docker Compose

```bash
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

3. Clone and deploy

```bash
git clone https://github.com/whilmarbitoco.git
cd fastapi-template-api
cp .env.sample .env
# Edit .env with production values
docker-compose up -d
```

4. Configure security group

- Allow inbound traffic on port 80

## Development

Run with auto-reload:

```bash
uvicorn app.main:app --reload
```

Format code:

```bash
black app/
```

Lint:

```bash
ruff check app/
```

Type check:

```bash
mypy app/
```

## License

MIT

## Author

Whilmar Bitoco - whlmrbitoco@gmail.com
