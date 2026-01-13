"""
Machine Learning Models for Housing Price Prediction
"""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR
from sklearn.neural_network import MLPRegressor
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
import warnings
warnings.filterwarnings('ignore')

class ModelTrainer:
    """Train and manage multiple ML models"""
    
    def __init__(self):
        self.models = {}
        self.trained_models = {}
        
    def initialize_models(self):
        """Initialize all models"""
        self.models = {
            'Linear Regression': LinearRegression(),
            'Random Forest': RandomForestRegressor(
                n_estimators=100,
                random_state=42,
                n_jobs=-1
            ),
            'Gradient Boosting': GradientBoostingRegressor(
                n_estimators=100,
                random_state=42
            ),
            'XGBoost': XGBRegressor(
                n_estimators=100,
                random_state=42,
                n_jobs=-1
            ),
            'LightGBM': LGBMRegressor(
                n_estimators=100,
                random_state=42,
                n_jobs=-1,
                verbose=-1
            ),
            'SVR': SVR(kernel='rbf', C=100, gamma='scale'),
            'Neural Network': MLPRegressor(
                hidden_layer_sizes=(100, 50),
                max_iter=500,
                random_state=42,
                early_stopping=True
            )
        }
        
        print(f"[SUCCESS] Initialized {len(self.models)} models")
        return self.models
    
    def train_all_models(self, X_train, y_train):
        """Train all models"""
        print("\n" + "="*50)
        print("TRAINING MODELS")
        print("="*50)
        
        self.trained_models = {}
        
        for name, model in self.models.items():
            print(f"\n[Training] {name}...")
            try:
                model.fit(X_train, y_train)
                self.trained_models[name] = model
                print(f"   [OK] {name} trained successfully")
            except Exception as e:
                print(f"   [ERROR] Error training {name}: {e}")
        
        print(f"\n[SUCCESS] Trained {len(self.trained_models)} models")
        return self.trained_models
    
    def predict_all(self, X_test):
        """Get predictions from all trained models"""
        predictions = {}
        
        for name, model in self.trained_models.items():
            try:
                pred = model.predict(X_test)
                predictions[name] = pred
            except Exception as e:
                print(f"[ERROR] Error predicting with {name}: {e}")
        
        return predictions
    
    def get_model(self, name):
        """Get a specific trained model"""
        return self.trained_models.get(name)
    
    def get_feature_importance(self, model_name='Random Forest'):
        """Get feature importance from tree-based models"""
        model = self.trained_models.get(model_name)
        
        if model is None:
            return None
        
        # Check if model has feature_importances_
        if hasattr(model, 'feature_importances_'):
            return model.feature_importances_
        else:
            return None
