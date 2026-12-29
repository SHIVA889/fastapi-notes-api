# """Application settings loaded from environment variables and `.env`.

# Routes, the database layer, and tests all call `get_settings()` instead of
# reading `os.environ` themselves. `lru_cache` keeps a single Settings object
# for the process so we do not re-parse the env file on every request.
# """

# from functools import lru_cache

# from pydantic_settings import BaseSettings, SettingsConfigDict
# from pydantic import computed_field

# class Settings(BaseSettings):
#     model_config = SettingsConfigDict(
#         env_file=".env",
#         env_file_encoding="utf-8",
#         extra="ignore",
#     )

#     app_name: str = "Task Management API"
#     debug: bool = False
#     # database_url:str="postgresql+asyncpg://postgres:pass@localhost:5432/task_api"
#     # test_database_url: str = (
#     #     "postgresql+asyncpg://postgres:postgres@localhost:5432/task_api_test"
#     # )
#     page_size_default: int = 20
#     page_size_max: int = 100
#     database_pass:str = "pass"

#     # JWT Auth 
#     secret_key:str
#     algorithm:str="HS256"
#     access_token_expiring_minutes:int=30

#     @computed_field
#     @property
#     def database_url(self)->str:
#         return f"postgresql+asyncpg://postgres:{self.database_pass}@localhost:5433/task_api"
        
  
#     @computed_field
#     @property
#     def test_database_url(self)->str:
#         return f"postgresql+asyncpg://postgres:{self.database_pass}@localhost:5433/task_api_test"

# @lru_cache
# def get_settings() -> Settings:
#     return Settings()




from functools import lru_cache
from pydantic import computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Task Management API"
    debug: bool = False

    page_size_default: int = 20
    page_size_max: int = 100

    # Database settings (defaults work on Windows; Docker overrides host/port)
    database_user: str = "postgres"
    database_pass: str = "pass"
    database_host: str = "localhost"
    database_port: int = 5433
    database_name: str = "notes_db"

    # JWT Auth
    secret_key: str
    algorithm: str = "HS256"
    access_token_expiring_minutes: int = 30

    @computed_field
    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.database_user}:{self.database_pass}"
            f"@{self.database_host}:{self.database_port}/{self.database_name}"
        )

    @computed_field
    @property
    def test_database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.database_user}:{self.database_pass}"
            f"@{self.database_host}:{self.database_port}/{self.database_name}_test"
        )

@lru_cache
def get_settings() -> Settings:
    return Settings()
