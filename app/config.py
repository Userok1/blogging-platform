import os
from dotenv import load_dotenv


class Config:
    _instance = None
    pg_url: str
    

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            load_dotenv()
        return cls._instance


    def __init__(self):
        self.pg_url = os.getenv("POSTGRESQL_URL")
        

    @property
    def POSTGRESQL_URL(self):
        return self.pg_url
    

app_config = Config()