
import pandas as pd
import os
from datetime import datetime

def clean_trendpulse_data():
    # Identify the JSON file in the data/ folder
    # We look for the file starting with 'trends_' and ending with '.json'
    data_folder = 'data'
    json_file = None
    
    if not os.path.exists(data_folder):
        print(f"Error: The folder '{data_folder}' does not exist.")
        return

    for file in os.listdir(data_folder):
        if file.startswith("trends_") and file.endswith(".json"):
            json_file = os.path.join(data_folder, file)
            break

    if not json_file:
        print("Error: No JSON data file found in the data/ folder.")
        return

    # --- Task 1: Load the JSON File ---
    df = pd.read_json(json_file)
    print(f"Loaded {len(df)} rows from {json_file}")

    # --- Task 2: Clean the Data ---
    
    # 1. Duplicates: remove rows with the same post_id
    df = df.drop_duplicates(subset=['post_id'])

    # 2. Missing values: drop rows where post_id, title, or score is missing
    df = df.dropna(subset=['post_id', 'title', 'score'])

    # 3. Data types: ensure score and num_comments are integers
    # fillna(0) ensures we don't crash if comments were somehow null after the dropna step
    df['score'] = df['score'].astype(int)
    df['num_comments'] = df['num_comments'].fillna(0).astype(int)

    # 4. Low quality: remove stories where score is less than 5
    df = df[df['score'] >= 5]

    # 5. Whitespace: strip extra spaces from the title column
    df['title'] = df['title'].str.strip()

    print(f"Rows remaining after cleaning: {len(df)}")

    # --- Task 3: Save as CSV ---
    output_file = os.path.join(data_folder, "trends_clean.csv")
    df.to_csv(output_file, index=False)

    print(f"Confirmation: Saved {len(df)} cleaned rows to {output_file}")
    
    # Print quick summary: how many stories per category
    print("\nSummary - Stories per Category:")
    summary = df['category'].value_counts()
    print(summary.to_string())

if __name__ == "__main__":
    clean_trendpulse_data()