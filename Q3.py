#Question 3: Does eating later at night affect my sleep time or sleep quality?


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sleep_habits.csv")

# Convert dinner time and bedtime into numerical hours
for column in ["dinner_time", "bed_time"]:
    time = pd.to_datetime(df[column], format="%H:%M")
    df[column + "_hour"] = time.dt.hour + time.dt.minute / 60

    # Treat times after midnight as later bedtimes
    df.loc[df[column + "_hour"] < 12, column + "_hour"] += 24

# Categorise dinner times (early vs late)
df["dinner_period"] = "Early dinner"
df.loc[df["dinner_time_hour"] >= 21, "dinner_period"] = "Late dinner"

# Compare averages
results = df.groupby("dinner_period").agg(
    average_bedtime=("bed_time_hour", "mean"),
    average_sleep_hours=("sleep_hrs", "mean"),
    average_sleep_quality=("sleep_quality_1_5", "mean"),
    nights=("sleep_quality_1_5", "count")
)

print(results.round(2))

# Calculate differences
difference = results.loc["Late dinner"] - results.loc["Early dinner"]

print(f"\nBedtime difference: {difference['average_bedtime'] * 60:.1f} minutes")
print(f"Sleep duration difference: {difference['average_sleep_hours'] * 60:.1f} minutes")
print(f"Sleep quality difference: {difference['average_sleep_quality']:.2f}")

# Graph 1: Dinner time and bedtime
results["average_bedtime"].plot(kind="bar", rot=0, color=["steelblue", "salmon"])

plt.title("Dinner Time and Bedtime")
plt.ylabel("Average bedtime")
plt.xlabel("")
plt.yticks(range(20, 31), [f"{h % 24:02d}:00" for h in range(20, 31)])
plt.ylim(20, 30)
plt.tight_layout()
plt.savefig("images/dinner_time_bedtime.png", dpi=300)
plt.show()

# Graph 2: Dinner time and sleep duration
results["average_sleep_hours"].plot(kind="bar", rot=0, color=["steelblue", "salmon"])

plt.title("Dinner Time and Sleep Duration")
plt.ylabel("Average hours of sleep")
plt.xlabel("")
plt.ylim(bottom=0)
plt.tight_layout()
plt.savefig("images/dinner_time_sleep_duration.png", dpi=300)
plt.show()

# Graph 3: Dinner time and sleep quality
results["average_sleep_quality"].plot(kind="bar", rot=0, color=["steelblue", "salmon"])

plt.title("Dinner Time and Sleep Quality")
plt.ylabel("Average sleep quality")
plt.xlabel("")
plt.ylim(0, 5)
plt.tight_layout()
plt.savefig("images/dinner_time_sleep_quality.png", dpi=300)
plt.show()