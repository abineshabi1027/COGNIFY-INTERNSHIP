import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv('Dataset .csv')
total_restaurants = len(df)
price_counts = df['Price range'].value_counts().sort_index()
price_percentages = (price_counts / total_restaurants) * 100
print("--- Percentage of restaurants in each price range ---")
for price_range, pct in price_percentages.items():
    print(f"Price Range {price_range}: {pct:.2f}% (Count: {price_counts[price_range]})")
plt.figure(figsize=(8, 6))
bars = plt.bar(
    price_counts.index.astype(str), 
    price_counts.values, 
    color='#4C72B0', 
    edgecolor='black'
)
plt.title('Distribution of Price Ranges Among Restaurants', fontsize=14)
plt.xlabel('Price Range', fontsize=12)
plt.ylabel('Number of Restaurants', fontsize=12)
for bar in bars:
    yval = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2, 
        yval + 50, 
        int(yval), 
        ha='center', 
        va='bottom', 
        fontsize=10
    )

plt.tight_layout()
plt.savefig('price_range_distribution.png')
