import pandas as pd
import numpy as np
import os

def analyze_trendpulse_data():
    input_path = 'data/trends_clean.csv'
    
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found. Please run the cleaning script first.")
        return

    # --- Task 1: Load and Explore ---
    df = pd.read_csv(input_path)
    
    print(f"Loaded data: {df.shape}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    avg_score_all = df['score'].mean()
    avg_comments_all = df['num_comments'].mean()
    
    print(f"\nAverage score    : {avg_score_all:,.0f}")
    print(f"Average comments : {avg_comments_all:,.0f}")

    # --- Task 2: Basic Analysis with NumPy ---
    # Converting columns to NumPy arrays for calculations
    scores = df['score'].values
    comments = df['num_comments'].values

    print("\n--- NumPy Stats ---")
    print(f"Mean score      : {np.mean(scores):,.0f}")
    print(f"Median score    : {np.median(scores):,.0f}")
    print(f"Std deviation   : {np.std(scores):,.0f}")
    print(f"Max score       : {np.max(scores):,.0f}")
    print(f"Min score       : {np.min(scores):,.0f}")

    # Which category has the most stories
    # value_counts() provides the counts, idxmax() gets the name of the top one
    top_category = df['category'].value_counts().idxmax()
    top_cat_count = df['category'].value_counts().max()
    print(f"\nMost stories in: {top_category} ({top_cat_count} stories)")

    # Which story has the most comments
    max_comments_idx = np.argmax(comments)
    most_commented_title = df.iloc[max_comments_idx]['title']
    most_commented_count = df.iloc[max_comments_idx]['num_comments']
    print(f"Most commented story: \"{most_commented_title}\" — {most_commented_count:,} comments")

    # --- Task 3: Add New Columns ---
    # Formula 1: engagement = num_comments / (score + 1)
    df['engagement'] = df['num_comments'] / (df['score'] + 1)
    
    # Formula 2: is_popular = True if score > average score
    df['is_popular'] = df['score'] > avg_score_all

    # --- Task 4: Save the Result ---
    output_path = 'data/trends_analysed.csv'
    df.to_csv(output_path, index=False)
    print(f"\nSaved to {output_path}")

if __name__ == "__main__":
    analyze_trendpulse_data()