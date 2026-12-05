from pydantic_settings import BaseSettings , SettingsConfigDict


class Sittings(BaseSettings):

    APP_NAME : str
    APP_VERSION : str
    FILE_ALLOWED_EXTNSIONS : list
    FILE_MAX_SIZE : int

    class Config:
        env_file = ".env"

def get_sittings():
    return Sittings()