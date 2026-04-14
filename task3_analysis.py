import pandas as pd
import numpy as np

# Step 1: Load CSV
file_path = "data/trends_clean.csv"

df = pd.read_csv(file_path)

print("Loaded data:", df.shape)

# Show first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Step 2: Basic Info
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print("\nAverage score:", round(avg_score, 2))
print("Average comments:", round(avg_comments, 2))

# Step 3: NumPy Analysis
scores = df["score"].values

print("\n--- NumPy Stats ---")
print("Mean score:", np.mean(scores))
print("Median score:", np.median(scores))
print("Std deviation:", np.std(scores))
print("Max score:", np.max(scores))
print("Min score:", np.min(scores))

# Category with most stories
top_category = df["category"].value_counts().idxmax()
top_count = df["category"].value_counts().max()

print(f"\nMost stories in: {top_category} ({top_count} stories)")

# Most commented story
max_comments_row = df.loc[df["num_comments"].idxmax()]

print("\nMost commented story:")
print(f'"{max_comments_row["title"]}" - {max_comments_row["num_comments"]} comments')

# Step 4: Add new columns

# Engagement
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular
df["is_popular"] = df["score"] > avg_score

# Step 5: Save file
output_path = "data/trends_analysed.csv"
df.to_csv(output_path, index=False)

print(f"\nSaved to {output_path}")