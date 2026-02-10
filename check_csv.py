import pandas as pd
import os

file_path = r"C:\Users\bishu\OneDrive\Desktop\ReviewIQ\data\Hanuai_task2_assignment.csv"

if os.path.exists(file_path):
    print(f"File found at: {file_path}")
    try:
        df = pd.read_csv(file_path, nrows=2)
        print("Columns:", list(df.columns))
    except Exception as e:
        print(f"Error reading CSV: {e}")
else:
    print(f"File NOT found at {file_path}")
    # List directory to debug
    print("Contents of data dir:")
    print(os.listdir(r"C:\Users\bishu\OneDrive\Desktop\ReviewIQ\data"))
