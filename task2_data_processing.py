import pandas as pd
import os

# Step 1: Load JSON file
file_path = "data/trends_20260414.json"   # 👈 change date if needed

df = pd.read_json(file_path)

print(f"Loaded {len(df)} stories from {file_path}")

# Step 2: Clean Data

# Remove duplicates
df = df.drop_duplicates(subset="post_id")
print("After removing duplicates:", len(df))

# Remove missing values
df = df.dropna(subset=["post_id", "title", "score"])
print("After removing nulls:", len(df))

# Convert data types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Remove low quality (score < 5)
df = df[df["score"] >= 5]
print("After removing low scores:", len(df))

# Remove extra spaces in title
df["title"] = df["title"].str.strip()

# Step 3: Save CSV
output_path = "data/trends_clean.csv"

df.to_csv(output_path, index=False)

print(f"Saved {len(df)} rows to {output_path}")

# Step 4: Summary
print("\nStories per category:")
print(df["category"].value_counts())