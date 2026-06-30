import pandas as pd
import folium
from folium.plugins import FastMarkerCluster

df = pd.read_csv('Dataset .csv')

geo_df = df[(df['Latitude'] != 0) & (df['Longitude'] != 0)].copy()

print(f"Plotting {len(geo_df)} restaurants out of {len(df)} total rows...")

map_center = [geo_df['Latitude'].mean(), geo_df['Longitude'].mean()]

restaurant_map = folium.Map(location=map_center, zoom_start=5)

locations = geo_df[['Latitude', 'Longitude']].values.tolist()

FastMarkerCluster(locations).add_to(restaurant_map)

map_filename = 'restaurant_clusters_map.html'
restaurant_map.save(map_filename)

print(f"\nSuccess! Map saved as '{map_filename}'.")
print("Open this HTML file in any web browser to interactively explore the geographic clusters.")
