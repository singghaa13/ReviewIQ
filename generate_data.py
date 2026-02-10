import pandas as pd
import random
import os

def generate_mock_data(n=60):
    titles = [
        "Great Battery Life", "Sound is amazing", "Terrible connectvity", "Not worth the price", 
        "Best headphones ever", "Charging issues", "Comfortable fit", "Noise cancellation is weak",
        "Love the color", "Fast shipping"
    ]
    texts = [
        "I utilize these for 10 hours a day and the battery is still at 80%.",
        "The noise cancellation is top tier, separates me from the world.",
        "Bluetooth drops constantly, very annoying component failure.",
        "Returning this, plastic feels cheap and broke after a week.",
        "A solid upgrade from the XM4s, but the price is steep.",
        "The charging port is loose and doesn't work half the time.",
        "I can wear these all day without my ears hurting.",
        "Expected better ANC for this price point.",
        "The midnight blue is stunning.",
        "Arrived in 2 days, excellent service."
    ]
    output = []
    for i in range(n):
        t = random.choice(titles)
        txt = random.choice(texts)
        # Simple logic to align rating with text for better demo
        if "Great" in t or "Best" in t or "Love" in t or "amazing" in t:
            rating = 5.0
        elif "Terrible" in t or "broke" in t or "issues" in t:
            rating = 1.0
        else:
            rating = 3.0
            
        output.append({
            "ID": i,
            "Title": t,
            "Review Text": txt,
            "Rating": rating,
            "Reviewer Name": f"User_{i}",
            "Date": "2023-10-01",
            "Source": "BestBuy.ca"
        })
    return pd.DataFrame(output)

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = generate_mock_data(100)
    df.to_csv("data/bestbuy_reviews.csv", index=False)
    print("Generated data/bestbuy_reviews.csv")
