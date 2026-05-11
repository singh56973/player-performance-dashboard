import pandas as pd
import json
import matplotlib.pyplot as plt

# Load JSON
with open("D:\\player-performance-dashboard\\data\\events\\match_1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

df = pd.json_normalize(data)

# Filter player
player_name = "Lionel Messi"

player_df = df[df["player.name"] == player_name]

# Extract locations
locations = player_df["location"].dropna()

x = []
y = []

for loc in locations:
    if isinstance(loc, list) and len(loc) == 2:
        x.append(loc[0])
        y.append(loc[1])

# Plot heatmap
plt.figure(figsize=(10,6))

plt.hist2d(x, y, bins=25)

plt.colorbar()

plt.title(f"{player_name} Activity Heatmap")

plt.xlabel("Pitch X")
plt.ylabel("Pitch Y")

plt.savefig("D:\\player-performance-dashboard\\visuals\\player_heatmap.png")

print("Heatmap saved.")