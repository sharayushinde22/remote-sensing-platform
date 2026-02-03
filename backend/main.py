from fastapi import FastAPI
from backend.database import Base, SessionLocal

from backend.routes.auth import auth_router
from backend.routes.upload import router as upload_router
from backend.routes.analysis import router as analysis_router

app = FastAPI(title="Remote Sensing Platform")

# Create DB tables
Base.metadata.create_all(bind=SessionLocal().bind)

# Include routers
app.include_router(auth_router)
app.include_router(upload_router)
app.include_router(analysis_router)

# Root endpoint
@app.get("/")
def root():
    return {"message": "Server is running! Go to /docs to test APIs"}
