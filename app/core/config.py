from decouple import config

class Settings:
    API_V1_STR = "/api/v1"
    SECRET_KEY = config("SECRET_KEY", default="your-secret-key-here")
    ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 8  # 8 dias
    SQLALCHEMY_DATABASE_URL = config("DATABASE_URL", default="sqlite:///./hemolife.db")

settings = Settings()
