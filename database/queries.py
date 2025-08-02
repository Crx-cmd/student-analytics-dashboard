# database/queries.py
from typing import Optional, Dict, Any, List
import pandas as pd
from database.connection import get_database_connection
from config.settings import settings

class StudentPerformanceQueries:
    """SQL queries for student performance data"""
    
    def __init__(self):
        self.db = get_database_connection()
    
    def get_all_students(self, limit: Optional[int] = None) -> pd.DataFrame:
        """Get all students performance data"""
        query = """
        SELECT *
        FROM students_performance
        ORDER BY COALESCE(id, 1)
        """
        
        if limit:
            query += f" LIMIT {limit}"
        
        return self.db.execute_query(query)
    
    def get_basic_statistics(self) -> Dict[str, Any]:
        """Get basic statistics about student performance"""
        query = """
        SELECT 
            COUNT(*) as total_students,
            AVG(Exam_Score) as avg_exam_score,
            AVG(Hours_Studied) as avg_hours_studied,
            AVG(Attendance) as avg_attendance,
            AVG(Sleep_Hours) as avg_sleep_hours,
            AVG(Previous_Scores) as avg_previous_scores,
            MIN(Exam_Score) as min_exam_score,
            MAX(Exam_Score) as max_exam_score,
            STDDEV(Exam_Score) as std_exam_score
        FROM students_performance
        """
        
        df = self.db.execute_query(query)
        if not df.empty:
            return df.iloc[0].to_dict()
        return {}
    
    def get_performance_by_gender(self) -> pd.DataFrame:
        """Get performance statistics by gender"""
        query = """
        SELECT 
            Gender,
            COUNT(*) as count,
            AVG(Exam_Score) as avg_score,
            AVG(Hours_Studied) as avg_hours_studied,
            AVG(Attendance) as avg_attendance
        FROM students_performance
        GROUP BY Gender
        ORDER BY avg_score DESC
        """
        return self.db.execute_query(query)
    
    def get_performance_by_school_type(self) -> pd.DataFrame:
        """Get performance statistics by school type"""
        query = """
        SELECT 
            School_Type,
            COUNT(*) as count,
            AVG(Exam_Score) as avg_score,
            AVG(Hours_Studied) as avg_hours_studied
        FROM students_performance
        GROUP BY School_Type
        ORDER BY avg_score DESC
        """
        return self.db.execute_query(query)
    
    def get_performance_by_family_income(self) -> pd.DataFrame:
        """Get performance statistics by family income"""
        query = """
        SELECT 
            Family_Income,
            COUNT(*) as count,
            AVG(Exam_Score) as avg_score,
            AVG(Hours_Studied) as avg_hours_studied
        FROM students_performance
        GROUP BY Family_Income
        ORDER BY avg_score DESC
        """
        return self.db.execute_query(query)
    
    def get_tutoring_impact(self) -> pd.DataFrame:
        """Analyze impact of tutoring sessions"""
        query = """
        SELECT 
            CASE 
                WHEN Tutoring_Sessions = 0 THEN 'No Tutoring'
                WHEN Tutoring_Sessions BETWEEN 1 AND 2 THEN 'Low (1-2)'
                WHEN Tutoring_Sessions BETWEEN 3 AND 5 THEN 'Medium (3-5)' 
                ELSE 'High (6+)'
            END as tutoring_level,
            COUNT(*) as count,
            AVG(Exam_Score) as avg_score
        FROM students_performance
        GROUP BY tutoring_level
        ORDER BY avg_score DESC
        """
        return self.db.execute_query(query)
    
    def get_study_hours_impact(self) -> pd.DataFrame:
        """Analyze impact of study hours"""
        query = """
        SELECT 
            CASE 
                WHEN Hours_Studied < 5 THEN 'Low (0-4h)'
                WHEN Hours_Studied BETWEEN 5 AND 10 THEN 'Medium (5-10h)'
                WHEN Hours_Studied BETWEEN 11 AND 15 THEN 'High (11-15h)'
                ELSE 'Very High (15+h)'
            END as study_hours_level,
            COUNT(*) as count,
            AVG(Exam_Score) as avg_score
        FROM students_performance
        GROUP BY study_hours_level
        ORDER BY avg_score DESC
        """
        return self.db.execute_query(query)
    
    def get_correlation_data(self) -> pd.DataFrame:
        """Get numeric data for correlation analysis"""
        numeric_cols = ', '.join(settings.NUMERIC_FEATURES + [settings.TARGET_COLUMN])
        query = f"""
        SELECT {numeric_cols}
        FROM students_performance
        WHERE Exam_Score IS NOT NULL
        """
        return self.db.execute_query(query)
    
    def get_categorical_analysis(self, column: str) -> pd.DataFrame:
        """Get analysis for a specific categorical column"""
        query = f"""
        SELECT 
            {column},
            COUNT(*) as count,
            AVG(Exam_Score) as avg_score,
            MIN(Exam_Score) as min_score,
            MAX(Exam_Score) as max_score
        FROM students_performance
        GROUP BY {column}
        ORDER BY avg_score DESC
        """
        return self.db.execute_query(query)
    
    def insert_student_performance(self, data: Dict[str, Any]) -> bool:
        """Insert new student performance record"""
        try:
            if not self.db.connect():
                return False
            
            columns = list(data.keys())
            placeholders = ', '.join(['%s'] * len(columns))
            columns_str = ', '.join(columns)
            
            query = f"""
            INSERT INTO students_performance ({columns_str})
            VALUES ({placeholders})
            """
            
            values = tuple(data.values())
            self.db.cursor.execute(query, values)
            self.db.connection.commit()
            return True
            
        except Exception as e:
            print(f"Fehler beim Einfügen: {e}")
            return False
        finally:
            self.db.disconnect()