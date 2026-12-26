from helper.config import get_sittings , Sittings

class BaseDataModel:

    def __init__(self,db_client:object):

        self.db_client = db_client
        self.app_sittings = get_sittings()