from  fastapi import FastAPI , APIRouter , Depends
from helper.config import get_sittings , Sittings
import os

base_router = APIRouter(prefix="/api/v1",tags=['/api/v1'])

@base_router.get("/")
async def Health_Check(app_sittings : Sittings = Depends(get_sittings)):

    # sittings = get_sittings()

    app_name = app_sittings.APP_NAME
    app_version = app_sittings.APP_VERSION

    return {
        "message":f"App {app_name} Works Fine with version {app_version} "
    }