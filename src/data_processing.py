"""
Data processing and preprocessing utilities
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import warnings
warnings.filterwarnings('ignore')

def load_data(file_path):
    """Load the dataset from CSV file"""
    df = pd.read_csv(file_path)
    print(f"[SUCCESS] Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")
    return df

def explore_data(df):
    """Perform basic data exploration"""
    print("\n" + "="*50)
    print("DATASET EXPLORATION")
    print("="*50)
    
    print(f"\n[DATASET] Shape: {df.shape}")
    print(f"\n[COLUMNS] Column Names:")
    for i, col in enumerate(df.columns, 1):
        print(f"  {i}. {col}")
    
    print(f"\n[DATA TYPES]")
    print(df.dtypes)
    
    print(f"\n[MISSING VALUES]")
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("  No missing values!")
    
    print(f"\n[STATISTICS] Summary:")
    print(df.describe())
    
    return df

def preprocess_data(df, target_column='PRICE'):
    """
    Preprocess the data for machine learning
    
    Parameters:
    -----------
    df : DataFrame
        Raw dataset
    target_column : str
        Name of the target variable (price)
    
    Returns:
    --------
    X : DataFrame
        Features
    y : Series
        Target variable
    """
    df = df.copy()
    
    # Handle missing values
    if df.isnull().sum().sum() > 0:
        # Fill numerical columns with median
        numerical_cols = df.select_dtypes(include=[np.number]).columns
        for col in numerical_cols:
            if df[col].isnull().sum() > 0:
                df[col].fillna(df[col].median(), inplace=True)
        
        # Fill categorical columns with mode
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            if df[col].isnull().sum() > 0:
                df[col].fillna(df[col].mode()[0], inplace=True)
    
    # Encode categorical variables
    label_encoders = {}
    categorical_cols = df.select_dtypes(include=['object']).columns
    
    for col in categorical_cols:
        if col != target_column:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col].astype(str))
            label_encoders[col] = le
    
    # Separate features and target
    if target_column in df.columns:
        X = df.drop(columns=[target_column])
        y = df[target_column]
    else:
        # If target column not found, assume last column is target
        X = df.iloc[:, :-1]
        y = df.iloc[:, -1]
    
    print(f"\n[SUCCESS] Preprocessing complete!")
    print(f"   Features: {X.shape[1]}")
    print(f"   Samples: {X.shape[0]}")
    
    return X, y, label_encoders

def split_data(X, y, test_size=0.2, random_state=42):
    """Split data into train and test sets"""
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    print(f"\n[SUCCESS] Data split:")
    print(f"   Training set: {X_train.shape[0]} samples")
    print(f"   Test set: {X_test.shape[0]} samples")
    
    return X_train, X_test, y_train, y_test

def scale_features(X_train, X_test):
    """Scale features using StandardScaler"""
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print(f"[SUCCESS] Features scaled")
    
    return X_train_scaled, X_test_scaled, scaler
