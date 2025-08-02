import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
from sklearn.compose import ColumnTransformer
from typing import Tuple, Dict, Any
from config.settings import settings

class StudentPerformancePreprocessor:
    """Data preprocessing for student performance ML models"""
    
    def __init__(self):
        self.preprocessor = None
        self.feature_names = None
        self.is_fitted = False
    
    def create_preprocessor(self):
        """Create preprocessing pipeline"""
        numeric_transformer = StandardScaler()
        categorical_transformer = OneHotEncoder(drop='first', sparse_output=False, handle_unknown='ignore')
        
        self.preprocessor = ColumnTransformer(
            transformers=[
                ('num', numeric_transformer, settings.NUMERIC_FEATURES),
                ('cat', categorical_transformer, settings.CATEGORICAL_FEATURES)
            ]
        )
    
    def prepare_features(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
        """Prepare features and target variable"""
        # Remove rows with missing target
        data = df.dropna(subset=[settings.TARGET_COLUMN]).copy()
        
        # Fill missing values
        for col in settings.NUMERIC_FEATURES:
            if col in data.columns:
                data[col] = data[col].fillna(data[col].median())
        
        for col in settings.CATEGORICAL_FEATURES:
            if col in data.columns:
                data[col] = data[col].fillna('Unknown')
        
        # Select features and target
        feature_cols = settings.NUMERIC_FEATURES + settings.CATEGORICAL_FEATURES
        available_features = [col for col in feature_cols if col in data.columns]
        
        X = data[available_features]
        y = data[settings.TARGET_COLUMN]
        
        return X, y
    
    def fit_transform(self, X: pd.DataFrame) -> np.ndarray:
        """Fit preprocessor and transform features"""
        if self.preprocessor is None:
            self.create_preprocessor()
        
        X_transformed = self.preprocessor.fit_transform(X)
        self.is_fitted = True
        
        # Store feature names
        numeric_features = [f for f in settings.NUMERIC_FEATURES if f in X.columns]
        
        categorical_feature_names = []
        if hasattr(self.preprocessor.named_transformers_['cat'], 'get_feature_names_out'):
            cat_features = [f for f in settings.CATEGORICAL_FEATURES if f in X.columns]
            categorical_feature_names = list(
                self.preprocessor.named_transformers_['cat'].get_feature_names_out(cat_features)
            )
        
        self.feature_names = numeric_features + categorical_feature_names
        
        return X_transformed
    
    def transform(self, X: pd.DataFrame) -> np.ndarray:
        """Transform features using fitted preprocessor"""
        if not self.is_fitted:
            raise ValueError("Preprocessor must be fitted first")
        
        return self.preprocessor.transform(X)
    
    def prepare_single_prediction(self, input_data: Dict[str, Any]) -> pd.DataFrame:
        """Prepare single sample for prediction"""
        # Create DataFrame with single row
        df = pd.DataFrame([input_data])
        
        # Ensure all required columns are present
        for col in settings.NUMERIC_FEATURES + settings.CATEGORICAL_FEATURES:
            if col not in df.columns:
                if col in settings.NUMERIC_FEATURES:
                    df[col] = 0
                else:
                    df[col] = 'Unknown'
        
        return df[settings.NUMERIC_FEATURES + settings.CATEGORICAL_FEATURES]
