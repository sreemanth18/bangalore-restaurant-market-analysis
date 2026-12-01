import pandas as pd

# Load restaurant data
data = pd.read_csv("data/restaurants.csv")

# Display restaurant data
print("BANGALORE RESTAURANT DATA")
print(data)

# Basic information
print("\nDATA SUMMARY")
print(data.describe())

# Average restaurant rating
print("\nAverage Rating:")
print(data["Rating"].mean())

# Highest rated restaurant
print("\nHighest Rated Restaurant:")
print(data.loc[data["Rating"].idxmax()])
import matplotlib.pyplot as plt

# Cuisine-wise restaurant count
data["Cuisine"].value_counts().plot(kind="bar")

plt.title("Restaurants by Cuisine")
plt.xlabel("Cuisine")
plt.ylabel("Number of Restaurants")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("cuisine_analysis.png")
plt.show()
# Restaurant ratings comparison
data.plot(
    x="Restaurant",
    y="Rating",
    kind="bar",
    title="Restaurant Ratings Comparison",
    legend=False
)

plt.ylabel("Rating")
plt.tight_layout()
plt.savefig("restaurant_ratings.png")
plt.show()

# Average cost comparison
data.plot(
    x="Restaurant",
    y="Average_Cost",
    kind="bar",
    title="Restaurant Average Cost Comparison",
    legend=False
)

plt.ylabel("Average Cost (₹)")
plt.tight_layout()
plt.savefig("restaurant_cost.png")
plt.show()