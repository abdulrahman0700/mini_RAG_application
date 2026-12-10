from helper.config import get_sittings , Sittings
import os

class baseController:
    
    def __init__(self):
        self.app_sittings = get_sittings()
        self.path_dir = os.path.dirname(os.path.dirname(__file__))
        self.file_dir = os.path.join(
            self.path_dir,
            "assets/files"
        )
