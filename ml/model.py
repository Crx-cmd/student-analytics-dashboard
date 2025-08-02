# ml/model.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from ml.preprocessing import StudentPerformancePreprocessor
import streamlit as st
import joblib
import os
from typing import Dict, Any, Optional
from config.settings import settings

class StudentPerformancePredictor:
    """ML model for predicting student exam scores"""
    
    def __init__(self):
        self.model = RandomForestRegressor(
            n_estimators=100,
            random_state=settings.RANDOM_STATE,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2
        )
        self.preprocessor = StudentPerformancePreprocessor()
        self.is_trained = False
        self.feature_importance = None
        self.model_metrics = {}
        self.feature_names = None
    
    def train_model(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Train the model on student performance data"""
        try:
            # Prepare data
            X, y = self.preprocessor.prepare_features(df)
            
            if len(X) < 20:
                return {"error": "Nicht genügend Daten für Training (mindestens 20 Datensätze erforderlich)"}
            
            # Preprocess features
            X_processed = self.preprocessor.fit_transform(X)
            self.feature_names = self.preprocessor.feature_names
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X_processed, y, test_size=settings.TEST_SIZE, random_state=settings.RANDOM_STATE
            )
            
            # Train model
            self.model.fit(X_train, y_train)
            self.is_trained = True
            
            # Predictions
            y_pred_train = self.model.predict(X_train)
            y_pred_test = self.model.predict(X_test)
            
            # Calculate metrics
            train_r2 = r2_score(y_train, y_pred_train)
            test_r2 = r2_score(y_test, y_pred_test)
            test_mse = mean_squared_error(y_test, y_pred_test)
            test_rmse = np.sqrt(test_mse)
            test_mae = mean_absolute_error(y_test, y_pred_test)
            
            # Cross-validation
            cv_scores = cross_val_score(self.model, X_processed, y, cv=5, scoring='r2')
            
            self.model_metrics = {
                'train_r2': train_r2,
                'test_r2': test_r2,
                'test_mse': test_mse,
                'test_rmse': test_rmse,
                'test_mae': test_mae,
                'cv_mean': cv_scores.mean(),
                'cv_std': cv_scores.std(),
                'train_size': len(X_train),
                'test_size': len(X_test)
            }
            
            # Feature importance
            if self.feature_names:
                self.feature_importance = pd.DataFrame({
                    'feature': self.feature_names,
                    'importance': self.model.feature_importances_
                }).sort_values('importance', ascending=False)
            
            return self.model_metrics
            
        except Exception as e:
            return {"error": f"Fehler beim Training: {str(e)}"}
    
    def predict_score(self, input_data: Dict[str, Any]) -> Optional[float]:
        """Predict exam score for given inputs"""
        if not self.is_trained:
            return None
        
        try:
            # Prepare input
            input_df = self.preprocessor.prepare_single_prediction(input_data)
            
            # Transform input
            input_processed = self.preprocessor.transform(input_df)
            
            # Make prediction
            prediction = self.model.predict(input_processed)[0]
            
            # Ensure prediction is within reasonable bounds
            return max(0, min(100, prediction))
            
        except Exception as e:
            st.error(f"Fehler bei der Vorhersage: {e}")
            return None
    
    def get_feature_importance(self) -> Optional[pd.DataFrame]:
        """Get feature importance DataFrame"""
        return self.feature_importance.head(15) if self.feature_importance is not None else None
    
    def get_model_metrics(self) -> Dict[str, Any]:
        """Get model performance metrics"""
        return self.model_metrics
