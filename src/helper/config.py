from pydantic_settings import BaseSettings , SettingsConfigDict


class Sittings(BaseSettings):

    APP_NAME : str
    APP_VERSION : str

    class Config:
        env_file = ".env"

def get_sittings():
    return Sittings()