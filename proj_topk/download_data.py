# Oliver Schneider
# MSE 240 Assignment 3 data download script
# Downloads the full dataset from Kaggle then moves it to the proj_topk/data/ folder
# You may want to delete the downloaded dataset or its folder afterwards
# However, note that this may interact with kagglehub if you use it


import kagglehub
import os
import shutil

# the data folder is next to this file, so the script works from any working directory
# run from the repository root with: python -m proj_topk.download_data
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

# Download latest version
path = kagglehub.dataset_download("jfreyberg/spotify-chart-data")

print("Path to dataset files:", path)
print (f"Checking for {DATA_DIR} folder...", end="")
if os.path.exists(DATA_DIR):
    print("exists!")
else:
    print (f"does not exist, creating {DATA_DIR} folder...", end="")
    os.mkdir(DATA_DIR)
    print ("done!")
print (f"Moving dataset from {path} to {DATA_DIR} folder...", end="")
# shutil.move works even when the kagglehub cache is on a different disk (os.rename does not)
shutil.move(os.path.join(path, "charts.csv"), os.path.join(DATA_DIR, "charts.csv"))
print("...done!")

