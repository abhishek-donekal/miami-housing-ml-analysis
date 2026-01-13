"""
Model evaluation and comparison utilities
"""
import numpy as np
import pandas as pd
from sklearn.metrics import (
    r2_score, mean_absolute_error, 
    mean_squared_error, mean_absolute_percentage_error
)
import matplotlib.pyplot as plt
import seaborn as sns

def calculate_metrics(y_true, y_pred):
    """Calculate evaluation metrics"""
    metrics = {
        'R² Score': r2_score(y_true, y_pred),
        'MAE': mean_absolute_error(y_true, y_pred),
        'MSE': mean_squared_error(y_true, y_pred),
        'RMSE': np.sqrt(mean_squared_error(y_true, y_pred)),
        'MAPE': mean_absolute_percentage_error(y_true, y_pred) * 100
    }
    return metrics

def evaluate_all_models(y_test, predictions):
    """Evaluate all models and return results"""
    print("\n" + "="*50)
    print("MODEL EVALUATION")
    print("="*50)
    
    results = {}
    
    for model_name, y_pred in predictions.items():
        metrics = calculate_metrics(y_test, y_pred)
        results[model_name] = metrics
        
        print(f"\n[MODEL] {model_name}:")
        print(f"   R² Score:  {metrics['R² Score']:.4f}")
        print(f"   MAE:       ${metrics['MAE']:,.2f}")
        print(f"   RMSE:      ${metrics['RMSE']:,.2f}")
        print(f"   MAPE:      {metrics['MAPE']:.2f}%")
    
    return results

def create_results_dataframe(results):
    """Create a DataFrame with all model results"""
    df = pd.DataFrame(results).T
    df = df.sort_values('R² Score', ascending=False)
    return df

def plot_model_comparison(results_df, save_path=None):
    """Plot comparison of all models"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # R² Score
    axes[0, 0].barh(results_df.index, results_df['R² Score'])
    axes[0, 0].set_xlabel('R² Score')
    axes[0, 0].set_title('R² Score Comparison')
    axes[0, 0].grid(axis='x', alpha=0.3)
    
    # RMSE
    axes[0, 1].barh(results_df.index, results_df['RMSE'])
    axes[0, 1].set_xlabel('RMSE ($)')
    axes[0, 1].set_title('RMSE Comparison')
    axes[0, 1].grid(axis='x', alpha=0.3)
    
    # MAE
    axes[1, 0].barh(results_df.index, results_df['MAE'])
    axes[1, 0].set_xlabel('MAE ($)')
    axes[1, 0].set_title('MAE Comparison')
    axes[1, 0].grid(axis='x', alpha=0.3)
    
    # MAPE
    axes[1, 1].barh(results_df.index, results_df['MAPE'])
    axes[1, 1].set_xlabel('MAPE (%)')
    axes[1, 1].set_title('MAPE Comparison')
    axes[1, 1].grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"[SUCCESS] Comparison plot saved to {save_path}")
    
    plt.show()

def plot_predictions(y_test, predictions, model_name, save_path=None):
    """Plot actual vs predicted values for a model"""
    y_pred = predictions[model_name]
    
    plt.figure(figsize=(10, 8))
    plt.scatter(y_test, y_pred, alpha=0.5)
    plt.plot([y_test.min(), y_test.max()], 
             [y_test.min(), y_test.max()], 
             'r--', lw=2, label='Perfect Prediction')
    plt.xlabel('Actual Price ($)')
    plt.ylabel('Predicted Price ($)')
    plt.title(f'{model_name} - Actual vs Predicted')
    plt.legend()
    plt.grid(alpha=0.3)
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()

def plot_residuals(y_test, predictions, model_name, save_path=None):
    """Plot residuals for a model"""
    y_pred = predictions[model_name]
    residuals = y_test - y_pred
    
    plt.figure(figsize=(10, 6))
    plt.scatter(y_pred, residuals, alpha=0.5)
    plt.axhline(y=0, color='r', linestyle='--')
    plt.xlabel('Predicted Price ($)')
    plt.ylabel('Residuals ($)')
    plt.title(f'{model_name} - Residual Plot')
    plt.grid(alpha=0.3)
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()
