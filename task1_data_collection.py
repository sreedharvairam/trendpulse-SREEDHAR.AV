import requests
import time
import json
import os
from datetime import datetime

BASE_URL = "https://hacker-news.firebaseio.com/v0"

HEADERS = {
    "User-Agent": "TrendPulse/1.0"
}

CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

MAX_PER_CATEGORY = 25
TOTAL_STORIES_TO_FETCH = 500


def fetch_top_story_ids():
    url = f"{BASE_URL}/topstories.json"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()[:TOTAL_STORIES_TO_FETCH]
    except Exception as e:
        print(f"Failed to fetch top story IDs: {e}")
        return []


def fetch_story(story_id):
    url = f"{BASE_URL}/item/{story_id}.json"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None


def categorize_story(title):
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return None


def main():
    story_ids = fetch_top_story_ids()
    categorized_data = {category: [] for category in CATEGORIES.keys()}

    for story_id in story_ids:
        story = fetch_story(story_id)
        if not story or "title" not in story:
            continue

        category = categorize_story(story["title"])
        if not category:
            continue

        if len(categorized_data[category]) >= MAX_PER_CATEGORY:
            continue

        story_data = {
            "post_id": story.get("id"),
            "title": story.get("title"),
            "category": category,
            "score": story.get("score", 0),
            "num_comments": story.get("descendants", 0),
            "author": story.get("by"),
            "collected_at": datetime.now().isoformat()
        }

        categorized_data[category].append(story_data)

        # Check if all categories are filled
        if all(len(categorized_data[cat]) >= MAX_PER_CATEGORY for cat in CATEGORIES):
            break

    # Sleep once per category as required
    for _ in CATEGORIES:
        time.sleep(2)

    # Flatten results
    final_data = []
    for stories in categorized_data.values():
        final_data.extend(stories)

    # Ensure directory exists
    os.makedirs("data", exist_ok=True)

    # Save JSON file
    output_path = "data/trends_20240115.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(final_data, f, indent=2)

    print(f"Saved {len(final_data)} stories to {output_path}")


if __name__ == "__main__":
    main()