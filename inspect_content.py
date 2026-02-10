import pandas as pd

try:
    df = pd.read_csv('data/Hanuai_task2_assignment.csv')
    print("Columns:", df.columns.tolist())
    
    candidates = ['CAUSAL_VERBATIM', 'Fix Condition', 'Review Text', 'Reviews', 'Comments', 'Description']
    found = [c for c in candidates if c in df.columns]
    
    print(f"\nFound candidates: {found}")
    
    for col in found:
        print(f"\n--- Sample from '{col}' ---")
        print(df[col].dropna().head(3).tolist())

except Exception as e:
    print(f"Error: {e}")
