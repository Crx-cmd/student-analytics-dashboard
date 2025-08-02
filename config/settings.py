# config/settings.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings for Student Performance Analytics"""
    
    # Database settings
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = int(os.getenv('DB_PORT', 5432))
    DB_NAME = os.getenv('DB_NAME', 'student_performance_db')
    DB_USER = os.getenv('DB_USER', '')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    
    # Application settings
    REFRESH_INTERVAL = int(os.getenv('REFRESH_INTERVAL', 30))
    MAX_ROWS_DISPLAY = int(os.getenv('MAX_ROWS_DISPLAY', 1000))
    
    # ML Model settings
    RANDOM_STATE = 42
    TEST_SIZE = 0.2
    
    # Feature columns based on your table structure
    NUMERIC_FEATURES = [
        'Hours_Studied', 'Attendance', 'Sleep_Hours', 'Previous_Scores',
        'Tutoring_Sessions', 'Physical_Activity'
    ]
    
    CATEGORICAL_FEATURES = [
        'Parental_Involvement', 'Access_to_Resources', 'Extracurricular_Activities',
        'Motivation_Level', 'Internet_Access', 'Family_Income', 'Teacher_Quality',
        'School_Type', 'Peer_Influence', 'Learning_Disabilities',
        'Parental_Education_Level', 'Distance_from_Home', 'Gender'
    ]
    
    TARGET_COLUMN = 'Exam_Score'
    
    @property
    def database_url(self):
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
