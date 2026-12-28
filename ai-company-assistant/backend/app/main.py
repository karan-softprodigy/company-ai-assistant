from fastapi import FastAPI
from app.core.config import settings

#create FastAPI application
app = FastAPI(
    title = settings.APP_NAME,
    description = settings.APP_DESCRIPTION,
    version = settings.APP_VERSION
)


#First Api endpoint
@app.get("/")  
def home():
    return {
        "message": f"Welcome to {settings.APP_NAME}!"
    }

#Health check api
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }
