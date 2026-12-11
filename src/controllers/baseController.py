from helper.config import get_sittings , Sittings
import os
import random
import string

class baseController:
    
    def __init__(self):
        self.app_sittings = get_sittings()
        self.path_dir = os.path.dirname(os.path.dirname(__file__)) # getting the directoy of this file
        self.file_dir = os.path.join(
            self.path_dir,
            "assets/files"
        )

    def generate_random_string(self,length : int=12):
        return ''.join(random.choices(string.ascii_lowercase + string.digits,k=length))