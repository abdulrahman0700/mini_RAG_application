from  fastapi import UploadFile
from .baseController import baseController
from models import  ResponseSignal


class DataValidator(baseController):
    
    def __init__(self):
        super().__init__()
        self.size_scale = 1048576

    def validate_upload_file(self, file : UploadFile):

        if file.content_type not in self.app_sittings.FILE_ALLOWED_TYPES:
            return False , ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value

        if file.size > self.app_sittings.FILE_MAX_SIZE * self.size_scale :
            return False , ResponseSignal.FILE_EXCEEDED_SIZE.value

        return True , ResponseSignal.FILE_VALIDATED_SUCCESS.value