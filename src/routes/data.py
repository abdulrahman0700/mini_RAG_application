from  fastapi import FastAPI , APIRouter , Depends , UploadFile
from helper.config import get_sittings , Sittings
from controllers import DataValidator
import os

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=['api_v1' ,'data']
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id:str , file : UploadFile , 
                    app_sittings : Sittings = Depends(get_sittings)):
    
    is_valid , file_uploaded_state = DataValidator().validate_upload_file(file=file)

    return {
        file_uploaded_state 
    }