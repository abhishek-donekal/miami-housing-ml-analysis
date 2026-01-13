"""
Script to download Miami Housing Dataset from Kaggle
"""
import os
import zipfile
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi

def download_dataset():
    """Download the Miami Housing dataset from Kaggle"""
    
    # Initialize Kaggle API
    api = KaggleApi()
    api.authenticate()
    
    # Dataset details
    dataset = "deepcontractor/miami-housing-dataset"
    data_dir = Path("data/raw")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Downloading dataset: {dataset}")
    print(f"Destination: {data_dir}")
    
    # Download dataset
    api.dataset_download_files(
        dataset,
        path=data_dir,
        unzip=True
    )
    
    print("✅ Dataset downloaded successfully!")
    print(f"📁 Files saved to: {data_dir.absolute()}")
    
    # List downloaded files
    files = list(data_dir.glob("*"))
    print("\n📄 Downloaded files:")
    for file in files:
        if file.is_file():
            print(f"  - {file.name}")

if __name__ == "__main__":
    try:
        download_dataset()
    except Exception as e:
        print(f"❌ Error downloading dataset: {e}")
        print("\n💡 Make sure you have:")
        print("  1. Kaggle API credentials in ~/.kaggle/kaggle.json")
        print("  2. Accepted the dataset terms on Kaggle")
        print("  3. Installed kaggle package: pip install kaggle")
