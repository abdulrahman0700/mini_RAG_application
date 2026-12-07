from  fastapi import UploadFile
from .baseController import baseController


class DataValidator(baseController):
    
    def __init__(self):
        super().__init__()
        self.size_scale = 1048576

    def validate_upload_file(self, file : UploadFile):

        if file.content_type not in self.app_sittings.FILE_ALLOWED_TYPES:
            return False , "File Type not Supported"

        if file.size > self.app_sittings.FILE_MAX_SIZE * self.size_scale :
            return False , "File Size exceeded"

        return True , "File Uploaded Successfully"