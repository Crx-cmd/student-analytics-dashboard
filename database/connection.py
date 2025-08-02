import psycopg2
import pandas as pd
import streamlit as st
from typing import Optional
from config.settings import settings

class DatabaseConnection:
    """Handle PostgreSQL database connections for student performance data"""
    
    def __init__(self):
        self.connection = None
        self.cursor = None
    
    def connect(self) -> bool:
        """Establish database connection"""
        try:
            self.connection = psycopg2.connect(
                host=settings.DB_HOST,
                port=settings.DB_PORT,
                database=settings.DB_NAME,
                user=settings.DB_USER,
                password=settings.DB_PASSWORD
            )
            self.cursor = self.connection.cursor()
            return True
        except Exception as e:
            st.error(f"Datenbankverbindung fehlgeschlagen: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()
    
    def execute_query(self, query: str, params: Optional[tuple] = None) -> pd.DataFrame:
        """Execute SQL query and return DataFrame"""
        try:
            if not self.connection or self.connection.closed:
                if not self.connect():
                    return pd.DataFrame()
            
            df = pd.read_sql_query(query, self.connection, params=params)
            return df
        except Exception as e:
            st.error(f"Fehler beim Ausführen der Abfrage: {e}")
            return pd.DataFrame()
    
    def test_connection(self) -> bool:
        """Test database connection"""
        try:
            if not self.connect():
                return False
            
            # Test with actual table
            self.cursor.execute("SELECT COUNT(*) FROM students_performance LIMIT 1")
            result = self.cursor.fetchone()
            return True
        except Exception as e:
            st.error(f"Verbindungstest fehlgeschlagen: {e}")
            return False
        finally:
            self.disconnect()

@st.cache_resource
def get_database_connection():
    """Get cached database connection"""
    return DatabaseConnection()
