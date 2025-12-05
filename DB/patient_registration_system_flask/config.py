# config.py
import os

DB_CONFIG = {
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "DB_Password"),
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "database": os.getenv("DB_NAME", "Patient_Registration_System"),
    "port": int(os.getenv("DB_PORT", 3306))
}

SECRET_KEY = os.getenv("SECRET_KEY", "SECRET_KEY")
