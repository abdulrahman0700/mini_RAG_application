from  fastapi import FastAPI , APIRouter
import os

base_router = APIRouter(prefix="/api/v1",tags=['base'])

@base_router.get("/")
def Health_Check():
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")
    return {
        "message":f"App {app_name} Works Fine with version {app_version} "
    }