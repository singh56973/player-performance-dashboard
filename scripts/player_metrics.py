import pandas as pd
import json

# Load JSON
with open("D:\\player-performance-dashboard\\data\\events\\match_1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

df = pd.json_normalize(data)

# Example player
player_name = "Lionel Messi"

player_df = df[df["player.name"] == player_name]

# Metrics
passes = player_df[player_df["type.name"] == "Pass"].shape[0]

shots = player_df[player_df["type.name"] == "Shot"].shape[0]

dribbles = player_df[player_df["type.name"] == "Dribble"].shape[0]

print("===== PLAYER PERFORMANCE =====")
print(f"Player: {player_name}")
print(f"Passes: {passes}")
print(f"Shots: {shots}")
print(f"Dribbles: {dribbles}")