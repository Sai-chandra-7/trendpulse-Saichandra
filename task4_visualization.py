# Task 4 - Visualizations

import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Create outputs folder

os.makedirs("outputs", exist_ok=True)

# 2. Load CSV file

df = pd.read_csv("data/trends_analysed.csv")

# 3. Helper function to shorten long titles

def shorten_title(title, max_length=50):
    title = str(title)
    if len(title) > max_length:
        return title[:max_length] + "..."
    return title

# 4. Prepare common data

top_10 = df.sort_values(by="score", ascending=False).head(10).copy()
top_10["short_title"] = top_10["title"].apply(shorten_title)
top_10 = top_10.iloc[::-1]

category_counts = df["category"].value_counts()

color_list = ["red", "blue", "green", "orange", "purple", "cyan", "brown", "pink", "gray", "olive"]

colors = df["is_popular"].astype(str).map({"True": "green", "False": "red"})
colors = colors.fillna("gray")

# 5. CHART 1: Top 10 Stories by Score

fig1 = plt.figure(figsize=(12, 7))
plt.barh(top_10["short_title"], top_10["score"], color="skyblue")
plt.title("Top 10 Stories by Score")
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.tight_layout()
fig1.savefig("outputs/chart1_top_stories.png")

# 6. CHART 2: Stories per Category

fig2 = plt.figure(figsize=(10, 6))
plt.bar(category_counts.index, category_counts.values, color=color_list[:len(category_counts)])
plt.title("Stories per Category")
plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.xticks(rotation=45)
plt.tight_layout()
fig2.savefig("outputs/chart2_categories.png")

# 7. CHART 3: Score vs Comments

fig3 = plt.figure(figsize=(10, 6))
plt.scatter(df["score"], df["num_comments"], c=colors, alpha=0.7)

# Manual legend
plt.scatter([], [], color="green", label="Popular")
plt.scatter([], [], color="red", label="Not Popular")

plt.title("Score vs Comments")
plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.legend()
plt.tight_layout()
fig3.savefig("outputs/chart3_scatter.png")

# 8. BONUS: Dashboard

fig4, axes = plt.subplots(2, 2, figsize=(16, 10))
fig4.suptitle("TrendPulse Dashboard", fontsize=16)

# Dashboard Chart 1
axes[0, 0].barh(top_10["short_title"], top_10["score"], color="skyblue")
axes[0, 0].set_title("Top 10 Stories by Score")
axes[0, 0].set_xlabel("Score")
axes[0, 0].set_ylabel("Story Title")

# Dashboard Chart 2
axes[0, 1].bar(category_counts.index, category_counts.values, color=color_list[:len(category_counts)])
axes[0, 1].set_title("Stories per Category")
axes[0, 1].set_xlabel("Category")
axes[0, 1].set_ylabel("Number of Stories")
axes[0, 1].tick_params(axis='x', rotation=45)

# Dashboard Chart 3
axes[1, 0].scatter(df["score"], df["num_comments"], c=colors, alpha=0.7)
axes[1, 0].scatter([], [], color="green", label="Popular")
axes[1, 0].scatter([], [], color="red", label="Not Popular")
axes[1, 0].set_title("Score vs Comments")
axes[1, 0].set_xlabel("Score")
axes[1, 0].set_ylabel("Number of Comments")
axes[1, 0].legend()

# Remove empty 4th subplot
fig4.delaxes(axes[1, 1])

fig4.tight_layout(rect=[0, 0, 1, 0.96])
fig4.savefig("outputs/dashboard.png")

# 9. Show ALL charts together

plt.show()

# 10. Final message

print("All charts displayed and saved successfully in outputs/ folder!")
print("Files created:")
print("1. outputs/chart1_top_stories.png")
print("2. outputs/chart2_categories.png")
print("3. outputs/chart3_scatter.png")
print("4. outputs/dashboard.png")