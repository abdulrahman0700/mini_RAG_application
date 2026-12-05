from helper.config import get_sittings , Sittings

class baseController:
    
    def __init__(self):
        self.app_sittings = get_sittings()
