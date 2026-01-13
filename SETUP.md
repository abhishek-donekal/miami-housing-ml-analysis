# Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Kaggle account (for dataset download)

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Set Up Kaggle API

1. **Get Kaggle API Credentials:**
   - Go to https://www.kaggle.com/account
   - Scroll down to "API" section
   - Click "Create New Token"
   - This downloads `kaggle.json` file

2. **Place Credentials:**
   
   **Windows:**
   ```powershell
   # Create .kaggle directory in your user folder
   New-Item -ItemType Directory -Force -Path $env:USERPROFILE\.kaggle
   
   # Copy kaggle.json to that directory
   Copy-Item kaggle.json $env:USERPROFILE\.kaggle\kaggle.json
   ```
   
   **Linux/Mac:**
   ```bash
   mkdir -p ~/.kaggle
   cp kaggle.json ~/.kaggle/kaggle.json
   chmod 600 ~/.kaggle/kaggle.json
   ```

3. **Accept Dataset Terms:**
   - Go to https://www.kaggle.com/datasets/deepcontractor/miami-housing-dataset
   - Click "New Notebook" or "Download" to accept terms

## Step 3: Download Dataset

```bash
python download_data.py
```

This will download the dataset to `data/raw/` directory.

## Step 4: Run Analysis

### Option 1: Run Main Script

```bash
python main.py
```

### Option 2: Use Jupyter Notebook

```bash
jupyter notebook notebooks/analysis.ipynb
```

## Project Structure

```
miami-housing-ml-analysis/
├── data/
│   └── raw/              # Dataset files (downloaded)
├── notebooks/
│   └── analysis.ipynb    # Jupyter notebook for analysis
├── src/
│   ├── __init__.py
│   ├── data_processing.py  # Data loading and preprocessing
│   ├── models.py           # ML models
│   └── evaluation.py       # Model evaluation
├── results/                # Output files (plots, CSV)
├── download_data.py        # Dataset download script
├── main.py                 # Main execution script
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

## Troubleshooting

### Kaggle API Issues

**Error: "401 - Unauthorized"**
- Check that `kaggle.json` is in the correct location
- Verify your API token is valid
- Make sure you've accepted the dataset terms on Kaggle

**Error: "403 - Forbidden"**
- You need to accept the dataset terms on Kaggle website
- Go to the dataset page and click "New Notebook" or "Download"

### Import Errors

If you get import errors:
```bash
# Make sure you're in the project root directory
cd miami-housing-ml-analysis

# Install dependencies again
pip install -r requirements.txt
```

### Dataset Not Found

If the dataset file is not found:
1. Check that `download_data.py` ran successfully
2. Look in `data/raw/` for CSV files
3. The script will try to find any CSV file in that directory

## Next Steps

1. Explore the dataset using the Jupyter notebook
2. Run the main script to see all models in action
3. Customize models and parameters in `src/models.py`
4. Add more visualizations in `src/evaluation.py`
