import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
data = pd.read_csv("IMDB Dataset.csv")

# Display first 5 rows
print(data.head(5))

# Check for null values
print(data.isnull().sum())

# 1. First Histogram: Runtime
plt.figure() # Creates a new window for the plot
# Standardised column name to 'Runtime' based on your unique() check
plt.hist(data['Runtime'], edgecolor='black', color='g') 
plt.ylabel('Count of Movies')
plt.xlabel('Runtime (minutes)')
plt.title('Movie Runtime Distribution')
plt.show()

# 2. Second Histogram: IMDB Rating
plt.figure()
plt.hist(data['IMDB_Rating'], edgecolor='black', color='b')
plt.ylabel('Count of Movies')
plt.xlabel('IMDB Rating')
plt.title('IMDB Rating Distribution')
plt.show()

# Check unique values
print(data['Runtime'].unique())

# 3. Third Histogram: Custom Bins for Runtime
bins_time = np.arange(80, 230, 10)
plt.figure()

plt.hist(data['Runtime'], edgecolor='black', bins=bins_time, color='g')
plt.ylabel('Count of Movies')
plt.xlabel('Runtime (minutes)')
plt.xticks(bins_time) # Match ticks to your custom bins
plt.title('Binned Runtime Distribution')
plt.show()

# Check unique ratings
print(data['IMDB_rating'].unique())

# 4. Fourth Histogram: Custom Bins for IMDB Rating
# Ratings usually range from 1 to 10. Adjusted bins to reflect this.
bins_rating = np.arange(1.0, 10.5, 0.5) 
plt.figure()
# Fixed: Changed from data['run †ime'] to data['IMDB_rating']
plt.hist(data['IMDB_Rating'], edgecolor='black', bins=bins_rating, color='m')
plt.ylabel('Count of Movies')
plt.xlabel('IMDB Rating')
plt.xticks(bins_rating) 
plt.show()