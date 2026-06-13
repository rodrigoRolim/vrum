from fastapi import FastAPI

from infra.database.init_db import init_db
from infra.web.routes.owner_routes import router as owner_router
from infra.web.routes.vehicle_routes import router as vehicle_router

init_db()

app = FastAPI()

app.include_router(owner_router)
app.include_router(vehicle_router)

# FastAPI
#    ↓
# Dependency Injection
#    ↓
# Use Case
#    ↓
# Repository Port
#    ↓
# SQLAlchemy Adapter

# HTTP Request
#    ↓
# FastAPI Route
#    ↓
# Pydantic Request Schema
#    ↓
# Use Case
#    ↓
# Repository Interface
#    ↓
# SQLAlchemy Repository
#    ↓
# SQLAlchemy Model
#    ↓
# Banco

# volta
# Banco
#    ↓
# SQLAlchemy Model
#    ↓
# Domain Entity
#    ↓
# Use Case
#    ↓
# Pydantic Response
#    ↓
# JSON HTTP
