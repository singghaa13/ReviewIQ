import pandas as pd
try:
    df = pd.read_csv('data/Hanuai_task2_assignment.csv')
    with open('columns.txt', 'w') as f:
        f.write(str(list(df.columns)))
    print("Saved columns to columns.txt")
except Exception as e:
    with open('columns.txt', 'w') as f:
        f.write(f"Error: {e}")
