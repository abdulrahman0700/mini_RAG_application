from .baseController import baseController
from fastapi import UploadFile
from models import ResponseSignal


class ProjectController(baseController):

    def __init__(self):
        super().__init__()