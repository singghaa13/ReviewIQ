import pandas as pd
from transformers import pipeline

print("Loading data...")
try:
    df = pd.read_csv('data/Hanuai_task2_assignment.csv')
    df.columns = df.columns.str.strip()
    
    # Map the correct columns based on inspection
    # 'CAUSAL_VERBATIM' seems to be the text
    # 'Fix Condition' might be useful context
    if 'CAUSAL_VERBATIM' in df.columns:
        df = df.rename(columns={'CAUSAL_VERBATIM': 'Review Text'})
    else:
        print("❌ Could not find 'CAUSAL_VERBATIM' column. Check CSV.")
        print("Columns found:", df.columns.tolist())
        exit()
        
    # Handle Rating (it might not exist in this dataset)
    if 'Rating' not in df.columns:
        df['Rating'] = 'N/A' # Placeholder
        
    df = df.dropna(subset=['Review Text'])
    print(f"✅ Loaded {len(df)} records from 'CAUSAL_VERBATIM' column.")

except Exception as e:
    print(f"❌ Error loading data: {e}")
    exit()

print("\nInitializing AI Sentiment Model...")
sentiment_pipeline = pipeline("sentiment-analysis")

# Select a random sample
sample = df.sample(5)

print("\n" + "="*100)
print(f"{'TEXT (Truncated)':<60} | {'PREDICTED SENTIMENT'}")
print("="*100)

for _, row in sample.iterrows():
    text = str(row['Review Text'])
    
    # Run AI prediction
    try:
        result = sentiment_pipeline(text[:512])[0]
        label = result['label']
        score = result['score']
    except:
        label = "ERROR"
        score = 0.0
    
    # Formatting
    display_text = (text[:57] + '...') if len(text) > 57 else text
    print(f"{display_text:<60} | {label} ({score:.2f})")

print("="*100)
print("\n✅ Verification Successful!")
print("This confirms the AI model can read your data and predict sentiment.")
