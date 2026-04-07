import numpy as np
import pandas as pd

# Load cleaned data from Task 2

df = pd.read_csv("data/trends_clean.csv")

# Make sure important columns are numeric

df["score"] = pd.to_numeric(df["score"] , errors = "coerce")
df["num_comments"] = pd.to_numeric(df["num_comments"] , errors = "coerce")

# Remove rows with missing requires values

df = df.dropna(subset = ["score" , "num_comments", "category" ,"title"])

# 1 . Load and explore

print(f"Loaded data: {df.shape}")

print("\n First 5 rows:")
print(df.head())

average_score = df["score"].mean()
average_comments = df["num_comments"].mean()

print(f"\n Average score: {average_score:.2f}")
print(f"\n Average comments: {average_comments:.2f}")

# 2. Basic analysis with numpy

scores = df["score"].to_numpy()

print("\nNumpy stats")
print(f"Mean score : {np.mean(scores):.2f}")
print(f"Median score : {np.median(scores):.2f}")
print(f"Std deviation : {np.std(scores):.2f}")
print(f"Max score : {np.max(scores)}")
print(f"Min score : {np.min(scores)}")

categories = df["category"].to_numpy()
unique_categories , counts = np.unique(categories , return_counts = True)
top_category_index = np.argmax(counts)

top_category = unique_categories[top_category_index]
top_category_count = counts[top_category_index]

print(f"\n Most stories in : {top_category} ({top_category_count} stories)")

comments = df["num_comments"].to_numpy()
most_commented_index = np.argmax(comments)

most_commented_title = df.loc[most_commented_index, "title"]
most_comments = df.loc[most_commented_index,"num_comments"]

print(f'Most commented story : "{most_commented_title}" - {most_comments} comments')

# 3. Adding new columns

df["engagement"] = df["num_comments"] / (df["score"] + 1)
df["is_popular"] = df["score"] > average_score

# 4 . Saving the results

output_file = "data/trends_analysed.csv"
df.to_csv(output_file , index = False)

print(f"\nSaved to {output_file}")