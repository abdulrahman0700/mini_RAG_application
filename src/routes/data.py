from  fastapi import FastAPI , APIRouter , Depends , UploadFile
from helper.config import get_sittings , Sittings
from controllers import DataValidator
import os

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=['/api/v1' ,'data']
)

@data_router.post("/upload/{project_id}")
async def Uploading(project_id:str , file : UploadFile , 
                    app_sittings : Sittings = Depends(get_sittings)):
    pass