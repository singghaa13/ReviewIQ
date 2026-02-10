import pandas as pd

try:
    df = pd.read_csv('data/Hanuai_task2_assignment.csv')
    print("Columns found in CSV:")
    print(df.columns.tolist())
except Exception as e:
    print(f"Error reading CSV: {e}")
