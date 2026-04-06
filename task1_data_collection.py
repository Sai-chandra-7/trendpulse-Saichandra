import requests
import json
import os
import time
from datetime import datetime

# API URLs and request headers
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

# Category keywords (case-insensitive)
CATEGORY_KEYWORDS = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

MAX_TOP_STORIES = 500
MAX_PER_CATEGORY = 25


# Function to assign category based on title
def assign_category(title):
    """
    Check the story title and return the matching category
    based on keywords. Returns None if no category matches.
    """
    if not title:
        return None

    title_lower = title.lower()

    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category

    return None

# Function to fetch top story IDs
def fetch_top_story_ids():
    """
    Fetch top story IDs from Hacker News.
    Returns the first 500 IDs.
    """
    try:
        response = requests.get(TOP_STORIES_URL, headers=HEADERS, timeout=10)
        response.raise_for_status()
        story_ids = response.json()
        return story_ids[:MAX_TOP_STORIES]
    except requests.RequestException as e:
        print(f"Failed to fetch top story IDs: {e}")
        return []

# Function to fetch story details by ID
def fetch_story_details(story_id):
    """
    Fetch details of a single story using its ID.
    Returns story JSON or None if request fails.
    """
    try:
        response = requests.get(ITEM_URL.format(story_id), headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None

# Main function
def main():
    # Fetch the top 500 story IDs
    story_ids = fetch_top_story_ids()

    if not story_ids:
        print("No story IDs found. Exiting.")
        return

    # Dictionary to store up to 25 stories per category
    collected = {
        "technology": [],
        "worldnews": [],
        "sports": [],
        "science": [],
        "entertainment": []
    }

    # Keep track of already added post IDs (avoid duplicates)
    added_ids = set()

    # Process stories one by one
    for story_id in story_ids:
        story = fetch_story_details(story_id)

        # If request failed or data is empty, skip
        if not story:
            continue

        # Only process actual story items
        if story.get("type") != "story":
            continue

        title = story.get("title", "")
        category = assign_category(title)

        # Skip if no category matched
        if category is None:
            continue

        # Skip if this category already has 25 stories
        if len(collected[category]) >= MAX_PER_CATEGORY:
            continue

        # Skip duplicate IDs
        if story.get("id") in added_ids:
            continue

        # Extract required fields
        story_data = {
            "post_id": story.get("id"),
            "title": story.get("title", ""),
            "category": category,
            "score": story.get("score", 0),
            "num_comments": story.get("descendants", 0),
            "author": story.get("by", ""),
            "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        # Add story to the correct category list
        collected[category].append(story_data)
        added_ids.add(story.get("id"))

        # If a category just became full, wait 2 seconds
        if len(collected[category]) == MAX_PER_CATEGORY:
            time.sleep(2)

        # Stop early if all 5 categories are full (125 total)
        all_full = all(len(stories) >= MAX_PER_CATEGORY for stories in collected.values())
        if all_full:
            break

    # Combine all category stories into one list
    all_stories = []

    for category_stories in collected.values():
        all_stories.extend(category_stories)

    # Create data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)

    # Create file name in required format: data/trends_YYYYMMDD.json
    date_str = datetime.now().strftime("%Y%m%d")
    file_path = f"data/trends_{date_str}.json"

    # Save stories to JSON file
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(all_stories, file, indent=4, ensure_ascii=False)

    # Print final output message
    print(f"Collected {len(all_stories)} stories. Saved to {file_path}")


# Run the script
if __name__ == "__main__":
    main()