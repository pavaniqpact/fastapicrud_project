from fastapi import FastAPI

from app.db.database import Base, engine
from app.routers.get_router import router

# Create tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI()

# Include router
app.include_router(router)