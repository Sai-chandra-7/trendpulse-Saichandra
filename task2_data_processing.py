import pandas as pd

# Task 2 - Clean the data & Save as CSV file

input_file = "data/trends_20260406.json"
output_file = "data/trends_clean.csv"

# Load the JSON file

try:
    df = pd.read_json(input_file)
    print(f"Loaded {len(df)} stories from {input_file}")
except Exception as e :
    print(f"Error loading JOSN file: {e}")
    exit()

# Remove duplicate stories based on post_id

df = df.drop_duplicates(subset = "post_id")
print(f"After removing duplicates: {len(df)}")

# Remove rows with missing values in important columns

df = df.dropna(subset = ["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# Strip extra spaces from the title column

df["title"] = df["title"].astype(str).str.strip()

# Convert score and num comments to numeric values

df["score"] = pd.to_numeric(df["score"] , errors = "coerce")
df["num_comments"] = pd.to_numeric(df["num_comments"] , errors = "coerce")

# Remove rows where score or num comments could not be converted

df = df.dropna(subset = ["score" , "num_comments"])

# Convert numeric columns to integers 

df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Remove low quality stories (score < 5)

df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# 3. Save the cleaned data as CSV file

df.to_csv(output_file , index = False)
print(f"\n Saved {len(df)} rows to {output_file}")

# 4. Print summary : stories per category

print("\n Stories per category:")
if "category" in df.columns:
    category_counts = df["category"].value_counts()
    for category , count in category_counts.items():
        print(f"{category:<15} {count}")

else:
    print("category column not found:")