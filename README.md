# Miami Housing Dataset - Predictive Analysis

This project performs predictive analysis on the Miami Housing Dataset using multiple machine learning models.

## 📊 Dataset

**Source:** [Kaggle - Miami Housing Dataset](https://www.kaggle.com/datasets/deepcontractor/miami-housing-dataset)

## 🎯 Objective

Predict housing prices in Miami using various machine learning algorithms and compare their performance.

## 🚀 Features

- Data exploration and visualization
- Data preprocessing and feature engineering
- Multiple ML models:
  - Linear Regression
  - Random Forest
  - Gradient Boosting (XGBoost)
  - Support Vector Regression
  - Neural Networks
- Model comparison and evaluation
- Feature importance analysis
- Predictions and visualizations

## 📁 Project Structure

```
.
├── data/
│   └── raw/              # Raw dataset files
├── notebooks/
│   └── analysis.ipynb   # Main analysis notebook
├── src/
│   ├── data_processing.py
│   ├── models.py
│   └── evaluation.py
├── requirements.txt
└── README.md
```

## 🛠️ Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up Kaggle API:
   - Get your Kaggle API credentials from https://www.kaggle.com/account
   - Place `kaggle.json` in `~/.kaggle/` (or `C:\Users\<username>\.kaggle\` on Windows)

3. Download dataset:
   ```bash
   python download_data.py
   ```

4. Run analysis:
   ```bash
   jupyter notebook notebooks/analysis.ipynb
   ```

## 📈 Models Used

- Linear Regression
- Random Forest Regressor
- XGBoost Regressor
- Support Vector Regression (SVR)
- Neural Network (MLPRegressor)

## 📊 Evaluation Metrics

- R² Score
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
