import pandas as pd
import json

# Load JSON file
with open("D:\\player-performance-dashboard\\data\\events\\match_1.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Normalize JSON
df = pd.json_normalize(data)

# Select useful columns
columns = [
    "player.name",
    "team.name",
    "type.name",
    "minute",
    "location"
]

df = df[columns]

print(df.head())