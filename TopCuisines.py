import pandas as pd


df = pd.read_csv('Dataset .csv')

cuisine_counts = df['Cuisines'].value_counts()
top_3_combinations = cuisine_counts.head(3)
total_restaurants = len(df)

print("Top 3 combinations:")
for cuisine, count in top_3_combinations.items():
    print(f"{cuisine}: {count} ({(count/total_restaurants)*100:.2f}%)")

individual_cuisines = df['Cuisines'].dropna().str.split(',').explode().str.strip()
top_3_individual = individual_cuisines.value_counts().head(3)

print("\nTop 3 individual:")
for cuisine, count in top_3_individual.items():
    print(f"{cuisine}: {count} ({(count/total_restaurants)*100:.2f}%)")
