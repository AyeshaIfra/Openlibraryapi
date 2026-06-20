from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    DATABASE_URL: str

    OPEN_LIBRARY_BASE_URL: str

    HTTP_TIMEOUT: int


    class Config:
        env_file = ".env"


settings = Settings()