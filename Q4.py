#Question 4: Does the type of day (University, Free or Work) change my sleep and wake-up patterns?

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sleep_habits.csv")

# Clean day type categories (remove unnecessary spaces)
df["day_type"] = df["day_type"].str.strip()

# Convert bedtime and wake-up time into numerical hours
for column in ["bed_time", "wake_time"]:
    time = pd.to_datetime(df[column], format="%H:%M")
    df[column + "_hour"] = time.dt.hour + time.dt.minute / 60

df.loc[df["bed_time_hour"] < 12, "bed_time_hour"] += 24

# Compare averages by day type
results = df.groupby("day_type").agg(
    average_bedtime=("bed_time_hour", "mean"),
    average_wake_time=("wake_time_hour", "mean"),
    average_sleep_hours=("sleep_hrs", "mean"),
    average_sleep_quality=("sleep_quality_1_5", "mean"),
    snooze_rate=("snoozed", "mean")
)

# Snooze rate into percentage
results["snooze_rate"] *= 100

print(results.round(2).to_string())

colors = ["lightblue", "lightcoral", "lightgreen"]

# Graph 1: Average bedtime
results["average_bedtime"].plot(kind="bar", rot=0, color=colors)

plt.title("Day Type and Bedtime")
plt.ylabel("Average bedtime")
plt.xlabel("")
plt.yticks(range(20, 31), [f"{h % 24:02d}:00" for h in range(20, 31)])
plt.ylim(20, 30)
plt.tight_layout()
plt.savefig("images/day_type_bedtime.png", dpi=300)
plt.show()

# Graph 2: Average wake-up time
results["average_wake_time"].plot(kind="bar", rot=0, color=colors)

plt.title("Day Type and Wake-up Time")
plt.ylabel("Average wake-up time")
plt.xlabel("")
plt.yticks(range(0, 25, 2), [f"{h % 24:02d}:00" for h in range(0, 25, 2)])
plt.ylim(0, 24)
plt.tight_layout()
plt.savefig("images/day_type_wake_time.png", dpi=300)
plt.show()

# Graph 3: Average sleep duration
results["average_sleep_hours"].plot(kind="bar", rot=0, color=colors)

plt.title("Day Type and Sleep Duration")
plt.ylabel("Average hours of sleep")
plt.xlabel("")
plt.ylim(bottom=0)
plt.tight_layout()
plt.savefig("images/day_type_sleep_duration.png", dpi=300)
plt.show()

# Graph 4: Average sleep quality
results["average_sleep_quality"].plot(kind="bar", rot=0, color=colors)

plt.title("Day Type and Sleep Quality")
plt.ylabel("Average sleep quality")
plt.xlabel("")
plt.ylim(0, 5)
plt.tight_layout()
plt.savefig("images/day_type_sleep_quality.png", dpi=300)
plt.show()

# Graph 5: Snooze rate
results["snooze_rate"].plot(kind="bar", rot=0, color=colors)

plt.title("Day Type and Alarm Snoozing")
plt.ylabel("Snooze rate (%)")
plt.xlabel("")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("images/day_type_snooze_rate.png", dpi=300)
plt.show()