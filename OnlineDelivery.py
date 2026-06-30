import pandas as pd
df = pd.read_csv('Dataset .csv')
total_restaurants = len(df)
delivery_counts = df['Has Online delivery'].value_counts()
delivery_percentages = (delivery_counts / total_restaurants) * 100

print("--- Online Delivery Availability ---")
for status, count in delivery_counts.items():
    pct = delivery_percentages[status]
    print(f"{status}: {count} restaurants ({pct:.2f}%)")

print("\n" + "="*40 + "\n")

avg_ratings = df.groupby('Has Online delivery')['Aggregate rating'].mean()

print("--- Average Rating Comparison ---")
print(f"Restaurants WITH online delivery (Yes): {avg_ratings['Yes']:.2f} / 5.0")
print(f"Restaurants WITHOUT online delivery (No): {avg_ratings['No']:.2f} / 5.0")
