# Project Interface using Tkinter 


import tkinter as tk
from tkinter import ttk, filedialog
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import FuncFormatter


BASE = Path(__file__).resolve().parent

df = pd.read_csv(BASE / "data" / "sleep_habits.csv")

df["day_type"] = df["day_type"].str.strip()
df["dinner_type"] = df["dinner_type"].str.strip()

original_columns = df.columns.tolist()


# Data preparation

def time_to_hours(column):
    parts = column.str.split(":")
    return parts.str[0].astype(float) + parts.str[1].astype(float) / 60


df["bed_hour"] = time_to_hours(df["bed_time"])
df["wake_hour"] = time_to_hours(df["wake_time"])
df["dinner_hour"] = time_to_hours(df["dinner_time"])

df.loc[df["bed_hour"] < 12, "bed_hour"] += 24
df.loc[df["dinner_hour"] < 12, "dinner_hour"] += 24

df["dinner_period"] = "Early dinner"
df.loc[df["dinner_hour"] >= 21, "dinner_period"] = "Late dinner"

df["caffeine"] = df["caffeine_night"].map({
    0: "No caffeine",
    1: "Caffeine"
})

df["fast_food"] = df["dinner_type"].map({
    "Healthy": 0,
    "Fast food": 1
})

df["snooze_rate"] = df["snoozed"] * 100


# Colours, main window

WHITE = "#FFFFFF"
GREEN = "#E8EFE9"
DARK = "#344D3C"
ACCENT = "#527A60"

root = tk.Tk()
root.title("Sleep & Lifestyle Analytics")
root.geometry("1100x780")
root.minsize(950, 680)
root.configure(bg=WHITE)

sidebar = tk.Frame(root, bg=GREEN, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

content = tk.Frame(root, bg=WHITE)
content.pack(side="right", fill="both", expand=True)

tk.Label(
    sidebar,
    text="Sleep & Lifestyle",
    font=("Arial", 17, "bold"),
    bg=GREEN,
    fg=DARK
).pack(pady=(30, 5))

tk.Label(
    sidebar,
    text="DCP Project",
    font=("Arial", 11),
    bg=GREEN,
    fg=ACCENT
).pack(pady=(0, 25))


# Interface functions

def clear_page():
    for widget in content.winfo_children():
        widget.destroy()


def heading(text):
    tk.Label(
        content,
        text=text,
        font=("Arial", 24, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(anchor="w", padx=25, pady=(25, 10))


def subheading(text):
    tk.Label(
        content,
        text=text,
        font=("Arial", 16, "bold"),
        bg=WHITE,
        fg=DARK
    ).pack(anchor="w", padx=25, pady=(15, 5))


def paragraph(text):
    label = tk.Label(
        content,
        text=text,
        font=("Arial", 12),
        bg=WHITE,
        fg=DARK,
        wraplength=670,
        justify="left"
    )
    label.pack(anchor="w", padx=25, pady=8)
    return label


# Overview page

def overview():
    clear_page()
    heading("Sleep Habits Analytics")

    paragraph(
        "An analysis of how eating habits, caffeine consumption "
        "and daily routines relate to sleep and morning behaviour."
    )

    subheading("Dataset Overview")

    stats = tk.Frame(content, bg=WHITE)
    stats.pack(fill="x", padx=25, pady=15)

    metrics = [
        ("Recorded days", len(df)),
        ("Average sleep", f"{df['sleep_hrs'].mean():.1f} hrs"),
        ("Sleep quality", f"{df['sleep_quality_1_5'].mean():.2f}/5"),
        ("Snooze rate", f"{df['snoozed'].mean() * 100:.1f}%")
    ]

    for name, value in metrics:
        card = tk.Frame(stats, bg=GREEN, padx=10, pady=20)
        card.pack(side="left", expand=True, fill="both", padx=4)

        tk.Label(
            card, text=value, font=("Arial", 20, "bold"),
            bg=GREEN, fg=ACCENT
        ).pack()

        tk.Label(
            card, text=name, font=("Arial", 11),
            bg=GREEN, fg=DARK
        ).pack()

    subheading("Research Questions")

    paragraph(
        "Q1. Does caffeine at night change how late I fall asleep or how good my sleep was?\n\n"
        "Q2. Does dinner type affect sleep quality?\n\n"
        "Q3. Does eating later at night affect my sleep time or sleep quality?\n\n"
        "Q4. Does the type of day change sleeping patterns?\n\n"
        "Q5. Which factors are most linked to snoozing or lateness?"
    )

    paragraph(
        "Use the navigation menu to explore the dataset, "
        "visualisations and findings."
    )


# Dataset explorer

def explore_dataset():
    clear_page()
    heading("Explore Dataset")

    paragraph("Filter and explore the collected sleep records.")

    filters = tk.Frame(content, bg=WHITE)
    filters.pack(anchor="w", padx=25, pady=10)

    tk.Label(filters, text="Day type", bg=WHITE).grid(row=0, column=0)

    day = ttk.Combobox(
        filters,
        values=["All"] + sorted(df["day_type"].dropna().unique()),
        state="readonly",
        width=15
    )
    day.set("All")
    day.grid(row=0, column=1, padx=10)

    tk.Label(filters, text="Dinner type", bg=WHITE).grid(row=0, column=2)

    dinner = ttk.Combobox(
        filters,
        values=["All"] + sorted(df["dinner_type"].dropna().unique()),
        state="readonly",
        width=15
    )
    dinner.set("All")
    dinner.grid(row=0, column=3, padx=10)

    count = tk.Label(content, bg=WHITE, fg=DARK)
    count.pack(anchor="w", padx=25, pady=5)

    table_frame = tk.Frame(content)
    table_frame.pack(fill="both", expand=True, padx=25, pady=15)

    table = ttk.Treeview(
        table_frame,
        columns=original_columns,
        show="headings"
    )

    vertical = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=table.yview
    )

    horizontal = ttk.Scrollbar(
        table_frame,
        orient="horizontal",
        command=table.xview
    )

    table.configure(
        yscrollcommand=vertical.set,
        xscrollcommand=horizontal.set
    )

    table.grid(row=0, column=0, sticky="nsew")
    vertical.grid(row=0, column=1, sticky="ns")
    horizontal.grid(row=1, column=0, sticky="ew")

    table_frame.rowconfigure(0, weight=1)
    table_frame.columnconfigure(0, weight=1)

    for column in original_columns:
        table.heading(column, text=column)
        table.column(column, width=130, anchor="center")

    def filtered_data():
        filtered = df

        if day.get() != "All":
            filtered = filtered[filtered["day_type"] == day.get()]

        if dinner.get() != "All":
            filtered = filtered[filtered["dinner_type"] == dinner.get()]

        return filtered[original_columns]

    def update_table(event=None):
        table.delete(*table.get_children())

        filtered = filtered_data()

        for row in filtered.itertuples(index=False, name=None):
            table.insert("", "end", values=row)

        count.config(text=f"Matching records: {len(filtered)}")

    def export_data():
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )

        if filename:
            filtered_data().to_csv(filename, index=False)

    day.bind("<<ComboboxSelected>>", update_table)
    dinner.bind("<<ComboboxSelected>>", update_table)

    ttk.Button(
        content,
        text="Export Filtered Data",
        command=export_data
    ).pack(pady=(0, 20))

    update_table()


# Research question information

questions = {
    "Q1 - Caffeine": {
        "title": "Nighttime Caffeine and Sleep",
        "question": "Does caffeine at night change how late I fall asleep or how good my sleep was?",
        "group": "caffeine",
        "metrics": {
            "Bedtime": "bed_hour",
            "Sleep Quality": "sleep_quality_1_5"
        },
        "findings": (
            "Nighttime caffeine was associated with later bedtimes "
            "and slightly lower sleep quality."
        )
    },

    "Q2 - Meal Type": {
        "title": "Dinner Type and Sleep Quality",
        "question": "Do healthy meals and fast food lead to different sleep quality?",
        "group": "dinner_type",
        "metrics": {
            "Sleep Quality": "sleep_quality_1_5"
        },
        "findings": (
            "Home-cooked meals were associated with better "
            "sleep quality compared to fast food."
        )
    },

    "Q3 - Dinner Time": {
        "title": "Dinner Time and Sleep",
        "question": "Does eating later at night affect my sleep time or sleep quality?",
        "group": "dinner_period",
        "metrics": {
            "Bedtime": "bed_hour",
            "Sleep Duration": "sleep_hrs",
            "Sleep Quality": "sleep_quality_1_5"
        },
        "findings": (
            "Early dinners are those before 21:00, while late "
            "dinners are those at or after 21:00. Select a "
            "measurement to compare the results."
        )
    },

    "Q4 - Daily Routine": {
        "title": "Daily Routine and Sleep Patterns",
        "question": "Does the type of day change my sleep and wake-up patterns?",
        "group": "day_type",
        "metrics": {
            "Bedtime": "bed_hour",
            "Wake-up Time": "wake_hour",
            "Sleep Duration": "sleep_hrs",
            "Sleep Quality": "sleep_quality_1_5",
            "Snooze Rate": "snooze_rate"
        },
        "findings": (
            "The results compare University, Free and Work days. "
            "Wake-up measurements refer to the following morning."
        )
    }
}


# Time formatting

def format_time(hours):
    minutes = round(hours * 60) % 1440
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


# Research question pages

def research_page(page):
    clear_page()

    info = questions[page]

    heading(info["title"])
    paragraph(info["question"])

    selector = ttk.Combobox(
        content,
        values=list(info["metrics"]),
        state="readonly",
        width=25
    )
    selector.pack(anchor="w", padx=25, pady=10)
    selector.current(0)

    figure = Figure(figsize=(7, 3.2), layout="constrained")
    ax = figure.add_subplot(111)

    canvas = FigureCanvasTkAgg(figure, master=content)
    canvas.get_tk_widget().pack(
        fill="both", expand=True, padx=25, pady=10
    )

    subheading("Results")
    results = paragraph("")

    subheading("Findings")
    paragraph(info["findings"])

    def update_graph(event=None):
        ax.clear()

        metric = selector.get()
        column = info["metrics"][metric]

        averages = df.groupby(info["group"])[column].mean().dropna()

        if column in ["bed_hour", "wake_hour"]:
            ax.plot(
                averages.index,
                averages.values,
                marker="o",
                markersize=9,
                linestyle="none",
                color=ACCENT
            )

            ax.yaxis.set_major_formatter(
                FuncFormatter(lambda value, position: format_time(value))
            )

            ax.margins(y=0.25)

            values = [
                f"{name}: {format_time(value)}"
                for name, value in averages.items()
            ]

        else:
            bars = ax.bar(
                averages.index,
                averages.values,
                color=ACCENT,
                width=0.5
            )

            ax.bar_label(bars, fmt="%.2f", padding=4)

            if column == "sleep_quality_1_5":
                ax.set_ylim(0, 5.5)

            elif column == "snooze_rate":
                ax.set_ylim(0, 110)

            else:
                ax.margins(y=0.15)

            unit = "%" if column == "snooze_rate" else ""

            values = [
                f"{name}: {value:.2f}{unit}"
                for name, value in averages.items()
            ]

        ax.set_title(f"Average {metric}")
        ax.set_ylabel(metric)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        results.config(text="   |   ".join(values))

        canvas.draw()

    selector.bind("<<ComboboxSelected>>", update_graph)

    update_graph()


# Q5 correlation analysis

def morning_habits():
    clear_page()

    heading("Snoozing and Lateness")

    paragraph(
        "Which factors are most linked to snoozing or being late?"
    )

    selector = ttk.Combobox(
        content,
        values=["Snoozing", "Lateness"],
        state="readonly",
        width=25
    )
    selector.pack(anchor="w", padx=25, pady=10)
    selector.current(0)

    features = df[[
        "caffeine_night",
        "fast_food",
        "dinner_hour",
        "bed_hour",
        "wake_hour",
        "sleep_hrs",
        "hrs_dinner_to_bed",
        "sleep_quality_1_5",
        "snoozed",
        "late"
    ]]

    day_types = pd.get_dummies(df["day_type"], dtype=int)

    features = pd.concat([features, day_types], axis=1)

    names = {
        "caffeine_night": "Nighttime Caffeine",
        "fast_food": "Fast Food",
        "dinner_hour": "Dinner Time",
        "bed_hour": "Bedtime",
        "wake_hour": "Wake-up Time",
        "sleep_hrs": "Sleep Duration",
        "hrs_dinner_to_bed": "Dinner to Bed Gap",
        "sleep_quality_1_5": "Sleep Quality",
        "snoozed": "Snoozing"
    }

    figure = Figure(figsize=(7, 4), layout="constrained")
    ax = figure.add_subplot(111)

    canvas = FigureCanvasTkAgg(figure, master=content)
    canvas.get_tk_widget().pack(
        fill="both", expand=True, padx=25, pady=10
    )

    subheading("Findings")
    findings = paragraph("")

    paragraph(
        "Correlation ranges from -1 to 1. "
        "Values close to zero indicate a weak linear relationship. "
        "Correlation does not imply causation."
    )

    def update_graph(event=None):
        ax.clear()

        if selector.get() == "Snoozing":
            correlations = features.corr()["snoozed"].drop(
                ["snoozed", "late"]
            )

        else:
            correlations = features.corr()["late"].drop("late")

        correlations = correlations.dropna()
        correlations = correlations.sort_values(key=abs)

        labels = [
            names.get(name, name)
            for name in correlations.index
        ]

        colours = [
            ACCENT if value >= 0 else "#A9B5AB"
            for value in correlations
        ]

        ax.barh(
            labels,
            correlations.values,
            color=colours
        )

        ax.axvline(0, color="grey", linewidth=1)
        ax.set_xlim(-1, 1)
        ax.set_xlabel("Correlation")
        ax.set_title(f"Factors Associated with {selector.get()}")
        ax.tick_params(axis="y", labelsize=9)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        if not correlations.empty:
            strongest = correlations.index[-1]
            value = correlations.iloc[-1]

            findings.config(
                text=f"The strongest relationship is with "
                f"{names.get(strongest, strongest)}, "
                f"with a correlation of {value:.2f}."
            )

        else:
            findings.config(text="Insufficient data for correlation.")

        canvas.draw()

    selector.bind("<<ComboboxSelected>>", update_graph)

    update_graph()


# Conclusions page

def conclusions():
    clear_page()

    heading("Project Conclusions")

    subheading("Findings")

    paragraph(
        "Nighttime caffeine consumption was associated with "
        "later bedtimes and lower sleep quality. Home-cooked "
        "meals were associated with better sleep quality. "
        "Daily routines and snoozing were among the factors "
        "most closely linked to morning behaviour."
    )

    subheading("What I Learned")

    paragraph(
        "I developed my skills in Python, Pandas and Matplotlib, "
        "including data collection, cleaning, transformation, "
        "visualisation and statistical analysis. I also learned "
        "how to interpret relationships without assuming causation."
    )

    subheading("What I Am Most Proud Of")

    paragraph(
        "I am most proud of developing a complete data analysis "
        "project using data that I collected myself. I transformed "
        "everyday observations into meaningful findings and "
        "created an interactive interface to present them."
    )

    subheading("Limitations")

    paragraph(
        "The dataset represents my personal experiences and "
        "cannot necessarily be generalised to other people. "
        "Other lifestyle factors may also influence the results."
    )


# Navigation menu

def open_page(page):
    if page == "Overview":
        overview()

    elif page == "Explore Dataset":
        explore_dataset()

    elif page == "Q5 - Morning Habits":
        morning_habits()

    elif page == "Conclusions":
        conclusions()

    else:
        research_page(page)


menu = [
    "Overview",
    "Explore Dataset",
    "Q1 - Caffeine",
    "Q2 - Meal Type",
    "Q3 - Dinner Time",
    "Q4 - Daily Routine",
    "Q5 - Morning Habits",
    "Conclusions"
]

for page in menu:
    ttk.Button(
        sidebar,
        text=page,
        command=lambda p=page: open_page(p)
    ).pack(fill="x", padx=15, pady=5)

tk.Label(
    sidebar,
    text="Python | Pandas | Tkinter",
    font=("Arial", 10),
    bg=GREEN,
    fg=ACCENT
).pack(side="bottom", pady=20)

overview()

root.mainloop()
