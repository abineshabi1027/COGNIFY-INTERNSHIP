import pandas as pd

df = pd.read_csv('Dataset .csv')

df = df.dropna(subset=['Cuisines'])

cuisine_combo_counts = df['Cuisines'].value_counts()

print("--- Top 10 Most Common Cuisine Combinations ---")
print(cuisine_combo_counts.head(10))
print("\n" + "="*50 + "\n")

combo_stats = df.groupby('Cuisines')['Aggregate rating'].agg(['mean', 'count'])

popular_combos = combo_stats[combo_stats['count'] >= 10]

top_rated_combos = popular_combos.sort_values(by='mean', ascending=False)

print("--- Top 10 Highest Rated Cuisine Combinations ---")
print("(Filtered for combinations with at least 10 restaurants)")
print(top_rated_combos.head(10))
