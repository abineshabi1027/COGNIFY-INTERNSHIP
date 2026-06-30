import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('Dataset .csv')

plt.figure(figsize=(8, 6))

rating_bins = [0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]

counts, bins, patches = plt.hist(
    df['Aggregate rating'], 
    bins=rating_bins, 
    color='#4C72B0', 
    edgecolor='black'
)
plt.title('Distribution of Aggregate Ratings', fontsize=14)
plt.xlabel('Aggregate Rating', fontsize=12)
plt.ylabel('Number of Restaurants', fontsize=12)

plt.tight_layout()
plt.savefig('rating_distribution.png')

max_count_index = counts.argmax()
most_common_range = f"{bins[max_count_index]:.1f} to {bins[max_count_index+1]:.1f}"
most_common_count = int(counts.max())

print("--- Rating Distribution ---")
print(f"The most common rating range is {most_common_range} with {most_common_count} restaurants.\n")

avg_votes = df['Votes'].mean()

print("--- Average Votes ---")
print(f"The average number of votes received by restaurants is: {avg_votes:.2f}")
