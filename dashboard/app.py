import streamlit as st
import pandas as pd
import json
import matplotlib.pyplot as plt
from pathlib import Path

# Get current file directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Correct JSON path
json_path = BASE_DIR / "D:\\player-performance-dashboard\\data\\events\\match_1.json"

# Load JSON
with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# Convert to DataFrame
df = pd.json_normalize(data)

# Streamlit UI
st.title("Football Player Performance Dashboard")

# Player dropdown
players = df["player.name"].dropna().unique()

selected_player = st.selectbox(
    "Select Player",
    players
)

player_df = df[df["player.name"] == selected_player]

# Metrics
passes = player_df[player_df["type.name"] == "Pass"].shape[0]
shots = player_df[player_df["type.name"] == "Shot"].shape[0]
dribbles = player_df[player_df["type.name"] == "Dribble"].shape[0]

# Display metrics
st.subheader("Player Statistics")

stats_df = pd.DataFrame({
    "Metric": ["Passes", "Shots", "Dribbles"],
    "Value": [passes, shots, dribbles]
})

st.write(stats_df)

# Bar chart
fig, ax = plt.subplots()

ax.bar(
    stats_df["Metric"],
    stats_df["Value"]
)

ax.set_title("Performance Metrics")

st.pyplot(fig)



# =========================
# PLAYER HEATMAP
# =========================

st.subheader("Player Activity Heatmap")

# Extract locations
locations = player_df["location"].dropna()

x = []
y = []

for loc in locations:
    if isinstance(loc, list) and len(loc) == 2:
        x.append(loc[0])
        y.append(loc[1])

# Create heatmap
fig2, ax2 = plt.subplots(figsize=(10, 6))

heatmap = ax2.hist2d(
    x,
    y,
    bins=25
)

plt.colorbar(heatmap[3], ax=ax2)

ax2.set_title(f"{selected_player} Activity Zones")

ax2.set_xlabel("Pitch Length")

ax2.set_ylabel("Pitch Width")

st.pyplot(fig2)