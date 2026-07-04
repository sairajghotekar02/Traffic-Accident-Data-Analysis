# ==============================
#  1. IMPORT LIBRARIES
# ==============================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap

# ==============================
#  2. LOAD DATASET
# ==============================
df = pd.read_csv("US_Accidents_March23.csv")  # change path if needed

print("Shape:", df.shape)
print(df.head())

# ==============================
#  3. DATA CLEANING
# ==============================
df = df[['Start_Time','Weather_Condition','Sunrise_Sunset',
         'Traffic_Signal','Junction','Amenity',
         'Start_Lat','Start_Lng']]

df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
df = df.dropna()

# ==============================
#  4. FEATURE ENGINEERING
# ==============================
df['Hour'] = df['Start_Time'].dt.hour
df['DayOfWeek'] = df['Start_Time'].dt.day_name()

print(df[['Hour','DayOfWeek']].head())

# ==============================
#  5. ACCIDENTS BY HOUR
# ==============================
plt.figure(figsize=(10,5))
sns.countplot(x='Hour', data=df, palette='viridis')
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.show()

# ==============================
#  6. ACCIDENTS BY DAY OF WEEK
# ==============================
plt.figure(figsize=(10,5))
order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']

sns.countplot(x='DayOfWeek', data=df, order=order, palette='coolwarm')
plt.title("Accidents by Day of Week")
plt.xticks(rotation=45)
plt.show()

# ==============================
#  7. WEATHER ANALYSIS
# ==============================
plt.figure(figsize=(12,6))

top_weather = df['Weather_Condition'].value_counts().head(10)
top_weather.plot(kind='bar', color='orange')

plt.title("Top Weather Conditions During Accidents")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")
plt.xticks(rotation=45)
plt.show()

# ==============================
#  8. DAY vs NIGHT ACCIDENTS
# ==============================
plt.figure(figsize=(6,4))
sns.countplot(x='Sunrise_Sunset', data=df, palette='Set2')
plt.title("Accidents: Day vs Night")
plt.show()

# ==============================
# ⚠️ 9. ROAD CONDITIONS IMPACT
# ==============================
road_factors = ['Traffic_Signal','Junction','Amenity']

road_counts = df[road_factors].sum()

plt.figure(figsize=(6,4))
road_counts.plot(kind='bar', color='red')
plt.title("Road Condition Factors in Accidents")
plt.ylabel("Count")
plt.show()

# ==============================
# 10. ACCIDENT HOTSPOTS (MAP)
# ==============================
sample_df = df.sample(5000)

map_accidents = folium.Map(
    location=[df['Start_Lat'].mean(), df['Start_Lng'].mean()],
    zoom_start=5
)

heat_data = list(zip(sample_df['Start_Lat'], sample_df['Start_Lng']))

HeatMap(heat_data, radius=8).add_to(map_accidents)

# Save map
map_accidents.save("accident_hotspots.html")

print("Heatmap saved as accident_hotspots.html")

# ==============================
#  11. EXTRA INSIGHT - TOP HOURS
# ==============================
print("\nTop Accident Hours:")
print(df['Hour'].value_counts().head(10))

print("\nTop Weather Conditions:")
print(df['Weather_Condition'].value_counts().head(10))