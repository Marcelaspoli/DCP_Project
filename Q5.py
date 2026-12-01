# Question 5: What factors are most linked to snoozing and being late?


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sleep_habits.csv")

# Clean categorical data
df["dinner_type"] = df["dinner_type"].str.strip()
df["day_type"] = df["day_type"].str.strip()

# Convert times into numerical hours
for column in ["dinner_time", "bed_time", "wake_time"]:
    time = pd.to_datetime(df[column], format="%H:%M")
    df[column + "_hour"] = time.dt.hour + time.dt.minute / 60

for column in ["dinner_time_hour", "bed_time_hour"]:
    df.loc[df[column] < 12, column] += 24

# Convert categories into numerical variables
df["fast_food"] = df["dinner_type"].map({"Healthy": 0, "Fast food": 1})

df = pd.get_dummies(df, columns=["day_type"], dtype=int) # Converts day types into separate binary columns

# Select factors for correlation analysis
factors = [
    "caffeine_night",
    "fast_food",
    "dinner_time_hour",
    "bed_time_hour",
    "wake_time_hour",
    "sleep_hrs",
    "hrs_dinner_to_bed",
    "sleep_quality_1_5",
    "day_type_University",
    "day_type_Free",
    "day_type_Work"
]

# Calculate correlations
correlations = df[factors + ["snoozed", "late"]].corr()

snooze_results = correlations.loc[factors, "snoozed"]
late_results = correlations.loc[factors + ["snoozed"], "late"]

# Sort by strength of correlation
snooze_results = snooze_results.sort_values(key=abs, ascending=False)
late_results = late_results.sort_values(key=abs, ascending=False)

print("Factors linked to snoozing:")
print(snooze_results.round(3))

print("\nFactors linked to being late:")
print(late_results.round(3))

# Graph 1: Factors linked to snoozing
snooze_results.sort_values().plot(
    kind="barh", figsize=(9, 6), color="blue"
)

plt.title("Factors Linked to Snoozing")
plt.xlabel("Correlation coefficient")
plt.xlim(-1, 1)
plt.axvline(0, color="black", linewidth=0.8)
plt.tight_layout()
plt.savefig("images/snoozing_factors.png", dpi=300)
plt.show()

# Graph 2: Factors linked to being late
late_results.sort_values().plot(
    kind="barh", figsize=(9, 6), color="red"
)

plt.title("Factors Linked to Being Late")
plt.xlabel("Correlation coefficient")
plt.xlim(-1, 1)
plt.axvline(0, color="black", linewidth=0.8)
plt.tight_layout()
plt.savefig("images/late_factors.png", dpi=300)
plt.show()