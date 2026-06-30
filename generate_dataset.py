"""
generate_dataset.py
--------------------
Creates a synthetic but realistic raw train journey dataset
(raw_train_data.csv) for the Sysslan IT Solutions Data Science
internship project: "Train Route Analysis and Journey Time Prediction".

The dataset intentionally contains messiness (missing values,
duplicate rows, inconsistent time formats) so that Level 1 and
Level 2 tasks (data overview + cleaning) have real work to do.
"""

import numpy as np
import pandas as pd

np.random.seed(42)

stations = [
    "New Delhi", "Mumbai Central", "Chennai Central", "Howrah Jn",
    "Bengaluru City", "Hyderabad Deccan", "Pune Jn", "Ahmedabad Jn",
    "Jaipur Jn", "Lucknow NR", "Patna Jn", "Bhopal Jn",
    "Nagpur Jn", "Kanpur Central", "Surat", "Coimbatore Jn",
    "Vijayawada Jn", "Guwahati", "Varanasi Jn", "Amritsar Jn"
]

train_names = [
    "Rajdhani Express", "Shatabdi Express", "Duronto Express",
    "Garib Rath", "Jan Shatabdi", "Superfast Express",
    "Intercity Express", "Mail Express", "Humsafar Express",
    "Sampark Kranti"
]

n_trains = 220
rows = []

for i in range(1, n_trains + 1):
    train_id = 10000 + i
    name = f"{np.random.choice(train_names)} {i:03d}"

    src, dst = np.random.choice(stations, size=2, replace=False)

    distance = np.random.randint(150, 1600)  # km
    stops = max(1, int(distance / np.random.uniform(60, 140)))

    # base speed varies by train type, introduces realistic duration
    avg_speed = np.random.uniform(55, 95)  # km/h
    duration_hours = distance / avg_speed + stops * np.random.uniform(0.03, 0.08)

    dep_hour = np.random.randint(0, 24)
    dep_min = np.random.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])

    dep_time_minutes = dep_hour * 60 + dep_min
    duration_min_true = round(duration_hours * 60)
    arr_time_minutes_abs = dep_time_minutes + duration_min_true  # true elapsed time, no wrap

    arr_hour = int((arr_time_minutes_abs // 60) % 24)
    arr_min = int(arr_time_minutes_abs % 60)

    # Format departure/arrival inconsistently on purpose (Level 2 cleaning target)
    if i % 3 == 0:
        dep_str = f"{dep_hour:02d}:{dep_min:02d}"
        arr_str = f"{arr_hour:02d}:{arr_min:02d}"
    elif i % 3 == 1:
        dep_str = f"{dep_hour % 12 or 12}:{dep_min:02d} {'AM' if dep_hour < 12 else 'PM'}"
        arr_str = f"{arr_hour % 12 or 12}:{arr_min:02d} {'AM' if arr_hour < 12 else 'PM'}"
    else:
        dep_str = f"{dep_hour:02d}.{dep_min:02d}"
        arr_str = f"{arr_hour:02d}.{arr_min:02d}"

    rows.append({
        "Train_ID": train_id,
        "Train_Name": name,
        "Source_Station": src,
        "Destination_Station": dst,
        "Distance_km": distance,
        "Number_of_Stops": stops,
        "Departure_Time": dep_str,
        "Arrival_Time": arr_str,
    })

df = pd.DataFrame(rows)

# --- Introduce messiness for cleaning practice ---

# 1. Missing values in Distance_km, Number_of_Stops, Arrival_Time
for col, frac in [("Distance_km", 0.04), ("Number_of_Stops", 0.03), ("Arrival_Time", 0.03)]:
    idx = df.sample(frac=frac, random_state=1).index
    df.loc[idx, col] = np.nan

# 2. Inconsistent station name casing/whitespace
messy_idx = df.sample(frac=0.05, random_state=2).index
df.loc[messy_idx, "Source_Station"] = df.loc[messy_idx, "Source_Station"].str.upper() + "  "

# 3. Duplicate rows
dupes = df.sample(frac=0.05, random_state=3)
df = pd.concat([df, dupes], ignore_index=True)

# 4. A few negative/invalid distance values (data entry errors)
bad_idx = df.sample(n=3, random_state=4).index
df.loc[bad_idx, "Distance_km"] = -1

# Shuffle rows
df = df.sample(frac=1, random_state=5).reset_index(drop=True)

df.to_csv("raw_train_data.csv", index=False)
print("Saved raw_train_data.csv with shape:", df.shape)
print(df.head())
