import pandas as pd

df = pd.read_csv('Dataset .csv')

restaurant_stats = df.groupby('Restaurant Name').agg({
    'Restaurant Name': 'count',           
    'Aggregate rating': 'mean',           
    'Votes': 'sum'                        
}).rename(columns={
    'Restaurant Name': 'Number of Outlets', 
    'Aggregate rating': 'Average Rating', 
    'Votes': 'Total Votes'
})
chains = restaurant_stats[restaurant_stats['Number of Outlets'] > 1]

print(f"Total unique restaurants in dataset: {len(restaurant_stats)}")
print(f"Total restaurant chains identified: {len(chains)}\n")
print("--- Top 5 Chains by Number of Outlets ---")
top_by_outlets = chains.sort_values(by='Number of Outlets', ascending=False).head(5)
print(top_by_outlets)
print("\n" + "="*50 + "\n")
print("--- Top 5 Most Popular Chains (By Total Votes) ---")
top_by_votes = chains.sort_values(by='Total Votes', ascending=False).head(5)
print(top_by_votes)
print("\n" + "="*50 + "\n")

significant_chains = chains[chains['Number of Outlets'] >= 5]

print("--- Top 5 Highest Rated Chains (Minimum 5 Outlets) ---")
top_by_rating = significant_chains.sort_values(by='Average Rating', ascending=False).head(5)
print(top_by_rating)
