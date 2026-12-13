# Marketplace

Marketplace is a full-stack application with a FastAPI backend, React frontend, and PostgreSQL database. The complete development environment runs with Docker Compose.

## Tech stack

- Backend: FastAPI, Python, and `uv`
- Frontend: React, Vite, and TypeScript
- Database: PostgreSQL
- Infrastructure: Docker and Docker Compose

## Project structure

```text
Marketplace/
├── backend/           # FastAPI application
├── frontend/          # React application
├── docker-compose.yml # Backend, frontend, and database services
├── .env.example       # Environment variable template
└── README.md
```

## Requirements

- Docker Desktop
- Git

Check the installation with:

```bash
docker --version
docker compose version
```

## Configuration

Create a local environment file:

```bash
cp .env.example .env
```

Review `.env` before starting the application. Do not commit `.env`.

## Start the project

From the repository root, run:

```bash
docker compose up --build
```

To start in the background:

```bash
docker compose up --build -d
```

Later starts can use:

```bash
docker compose up -d
```

## Application URLs

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| Swagger documentation | http://localhost:8000/docs |
| ReDoc documentation | http://localhost:8000/redoc |
| Health check | http://localhost:8000/api/v1/health |

## Common commands

```bash
# Show running containers
docker compose ps

# Follow all logs
docker compose logs -f

# Follow backend logs
docker compose logs -f backend

# Restart services
docker compose restart

# Stop services
docker compose down
```

To stop services and delete PostgreSQL data:

```bash
docker compose down -v
```

Use `-v` only when you intentionally want a clean database.

## Database migrations

Run migrations inside the backend container:

```bash
docker compose exec backend uv run alembic upgrade head
```

After changing SQLAlchemy models, create and apply a migration:

```bash
docker compose exec backend uv run alembic revision --autogenerate -m "describe the change"
docker compose exec backend uv run alembic upgrade head
```

## Development

The Compose setup mounts `backend/` and `frontend/` into their containers. Backend reload and the Vite development server should reflect source changes automatically.

Run backend tests:

```bash
docker compose exec backend uv run pytest
```

## Git and Docker ignore files

This project uses one Git repository at the Marketplace root. The root `.gitignore` excludes local environment files, Python virtual environments, Python caches, Node dependencies, and frontend build output.

Each Docker build context has its own `.dockerignore`:

```text
backend/.dockerignore
frontend/.dockerignore
```

These files keep unnecessary files out of Docker image builds.

## Troubleshooting

Rebuild images after changing a Dockerfile or dependency file:

```bash
docker compose build --no-cache
docker compose up
```

Inspect individual service logs:

```bash
docker compose logs backend
docker compose logs frontend
docker compose logs postgres
```

If PostgreSQL has a broken local state, recreate it:

```bash
docker compose down -v
docker compose up --build
```

This removes all PostgreSQL data stored by this Compose project.
