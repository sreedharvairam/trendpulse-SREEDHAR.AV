
import pandas as pd
import matplotlib.pyplot as plt
import os

def visualize_trendpulse_data():
    input_path = 'data/trends_analysed.csv'
    output_dir = 'outputs/'
    
    # 1 — Setup
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found.")
        return
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    df = pd.read_csv(input_path)

    # 2 — Chart 1: Top 10 Stories by Score
    plt.figure(figsize=(10, 6))
    top_10 = df.nlargest(10, 'score').sort_values('score', ascending=True)
    
    # Shorten titles longer than 50 characters
    short_titles = [t[:47] + "..." if len(t) > 50 else t for t in top_10['title']]
    
    plt.barh(short_titles, top_10['score'], color='skyblue')
    plt.title('Top 10 Stories by Score')
    plt.xlabel('Score')
    plt.ylabel('Story Title')
    plt.tight_layout()
    plt.savefig(f'{output_dir}chart1_top_stories.png')
    plt.show()

    # 3 — Chart 2: Stories per Category
    plt.figure(figsize=(8, 6))
    cat_counts = df['category'].value_counts()
    colors = ['gold', 'lightgreen', 'coral', 'lightskyblue', 'orchid']
    
    cat_counts.plot(kind='bar', color=colors[:len(cat_counts)])
    plt.title('Number of Stories per Category')
    plt.xlabel('Category')
    plt.ylabel('Count')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f'{output_dir}chart2_categories.png')
    plt.show()

    # 4 — Chart 3: Score vs Comments
    plt.figure(figsize=(8, 6))
    popular = df[df['is_popular'] == True]
    not_popular = df[df['is_popular'] == False]
    
    plt.scatter(not_popular['score'], not_popular['num_comments'], alpha=0.5, label='Not Popular', c='blue')
    plt.scatter(popular['score'], popular['num_comments'], alpha=0.5, label='Popular', c='red')
    
    plt.title('Score vs Comments')
    plt.xlabel('Score')
    plt.ylabel('Number of Comments')
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'{output_dir}chart3_scatter.png')
    plt.show()

    # Bonus — Dashboard
    fig, axs = plt.subplots(2, 2, figsize=(15, 12))
    fig.suptitle('TrendPulse Dashboard', fontsize=20)

    # Subplot 1: Top 10
    axs[0, 0].barh(short_titles, top_10['score'], color='skyblue')
    axs[0, 0].set_title('Top 10 Stories')
    
    # Subplot 2: Categories
    cat_counts.plot(kind='bar', color=colors[:len(cat_counts)], ax=axs[0, 1])
    axs[0, 1].set_title('Stories per Category')
    
    # Subplot 3: Scatter
    axs[1, 0].scatter(not_popular['score'], not_popular['num_comments'], alpha=0.5, c='blue', label='Normal')
    axs[1, 0].scatter(popular['score'], popular['num_comments'], alpha=0.5, c='red', label='Popular')
    axs[1, 0].set_title('Score vs Comments')
    axs[1, 0].legend()

    # Hide the 4th empty subplot
    axs[1, 1].axis('off')

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    plt.savefig(f'{output_dir}dashboard.png')
    plt.show()
    
    print(f"Visualization complete. Files saved in the '{output_dir}' folder.")

if __name__ == "__main__":
    visualize_trendpulse_data()