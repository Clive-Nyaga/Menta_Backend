import os

class Config:
    # Use absolute path to ensure database is in project root
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(BASE_DIR, "mental_health.db")}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = 'your-super-secret-jwt-key-change-in-production'
    SECRET_KEY = 'your-flask-secret-key-change-in-production'
    DEBUG = True