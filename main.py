"""
Main script for Miami Housing Price Prediction
"""
import sys
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

from src.data_processing import (
    load_data, explore_data, preprocess_data, 
    split_data, scale_features
)
from src.models import ModelTrainer
from src.evaluation import (
    evaluate_all_models, create_results_dataframe,
    plot_model_comparison, plot_predictions
)

def main():
    """Main execution function"""
    print("="*60)
    print("MIAMI HOUSING PRICE PREDICTION - ML ANALYSIS")
    print("="*60)
    
    # Step 1: Load data
    print("\n[Step 1] Loading data...")
    data_path = Path("data/raw/miami-housing.csv")
    
    if not data_path.exists():
        # Try alternative names
        data_dir = Path("data/raw")
        csv_files = list(data_dir.glob("*.csv"))
        if csv_files:
            data_path = csv_files[0]
            print(f"   Found: {data_path}")
        else:
            print("[ERROR] Dataset not found!")
            print("   Please run: python download_data.py")
            return
    
    df = load_data(data_path)
    
    # Step 2: Explore data
    print("\n[Step 2] Exploring data...")
    explore_data(df)
    
    # Step 3: Preprocess data
    print("\n[Step 3] Preprocessing data...")
    X, y, encoders = preprocess_data(df)
    
    # Step 4: Split data
    print("\n[Step 4] Splitting data...")
    X_train, X_test, y_train, y_test = split_data(X, y)
    
    # Step 5: Scale features
    print("\n[Step 5] Scaling features...")
    X_train_scaled, X_test_scaled, scaler = scale_features(X_train, X_test)
    
    # Step 6: Initialize and train models
    print("\n[Step 6] Training models...")
    trainer = ModelTrainer()
    trainer.initialize_models()
    trainer.train_all_models(X_train_scaled, y_train)
    
    # Step 7: Make predictions
    print("\n[Step 7] Making predictions...")
    predictions = trainer.predict_all(X_test_scaled)
    
    # Step 8: Evaluate models
    print("\n[Step 8] Evaluating models...")
    results = evaluate_all_models(y_test, predictions)
    
    # Step 9: Create comparison
    print("\n[Step 9] Creating comparison...")
    results_df = create_results_dataframe(results)
    print("\n" + "="*60)
    print("FINAL RESULTS SUMMARY")
    print("="*60)
    print(results_df.to_string())
    
    # Step 10: Visualizations
    print("\n[Step 10] Generating visualizations...")
    plot_model_comparison(results_df, save_path="results/model_comparison.png")
    
    # Plot predictions for best model
    best_model = results_df.index[0]
    print(f"\n[Best Model] {best_model}")
    plot_predictions(y_test, predictions, best_model, 
                    save_path=f"results/{best_model.lower().replace(' ', '_')}_predictions.png")
    
    # Save results
    results_df.to_csv("results/model_results.csv")
    print("\n[SUCCESS] Results saved to results/model_results.csv")
    
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    # Create results directory
    Path("results").mkdir(exist_ok=True)
    
    main()
