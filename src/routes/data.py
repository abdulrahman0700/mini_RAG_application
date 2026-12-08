from  fastapi import FastAPI , APIRouter , Depends , UploadFile , status
from fastapi.responses import JSONResponse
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

    if not is_valid :
        return JSONResponse(
            status.HTTP_400_BAD_REQUEST,
            content={
                "signal": file_uploaded_state
            }
        )
    elif is_valid :
        return JSONResponse(
            status.HTTP_200_OK,
            content={
                "signal": file_uploaded_state
            }
        )
        