# Sleep & Behavioural Analytics
### Data Centric Programming Assignment 2026

https://github.com/skooter500/dcp26-assignment/blob/main/dataset_assignment.md

A personal dataset tracking my night-time routine, built to find out whether anything I do in the evening affects how I wake up the next day.

## Description of the project

I built my own dataset by recording my evening routine (dinner, caffeine, bedtime) and how I woke up the next day. I then analyse it to see which parts of my routine are linked to my sleep and my mornings.

## Questions to be answered

- Does **caffeine at night** change how late I fall asleep or how good my sleep was?
- Do **healthy meals** vs **fast food** lead to different sleep quality?
- Does eating **later at night** affect my sleep time or sleep quality?
- Does the type of day (**University**, **Free** or **Work**) change my sleep and wake-up patterns?
- Which factors are most linked to **snoozing** or being **late**?

## Data Dictionary

The data is recorded in `data/sleep_habits.csv` (the same data also lives in `DCP_dataset.xlsx`). One row per night, logged every morning.

| Column | Type | Units / values | How it is measured |
|--------|------|----------------|--------------------|
| `date` | date | YYYY-MM-DD | Calendar date of the entry |
| `weekday` | text | Mon-Sun | Calculated from `date` |
| `day_type` | category | University, Free, Work | What kind of day it was |
| `dinner_type` | category | Healthy, Fast food | Type of my last main meal of the day (Healthy = home-cooked meal, Fast food = takeaway or fast food) |
| `dinner_time` | time | HH:MM, 24-hour (e.g. 20:30) | Time I started eating that meal. 00:00 is midnight |
| `caffeine_night` | binary | 0 = no, 1 = yes | 1 if I had any caffeine in the evening (after 18:00) |
| `bed_time` | time | HH:MM, 24-hour (e.g. 23:45) | Time I went to sleep on the night of this date. Times after midnight (e.g. 01:00) belong to the night of this date |
| `wake_time` | time | HH:MM, 24-hour (e.g. 07:30) | Time I woke up the next morning |
| `sleep_hrs` | number | hours, 1 decimal (e.g. 8.0) | Calculated: time from `bed_time` to `wake_time`, handling midnight |
| `hrs_dinner_to_bed` | number | hours, 1 decimal (e.g. 5.0) | Calculated: time from `dinner_time` to `bed_time` |
| `sleep_quality` | integer | 1 (poor) to 5 (great) | My own rating of how good my sleep was, given each morning |
| `snoozed` | binary | 0 = no, 1 = yes | 1 if I snoozed my alarm that morning |
| `late` | binary | 0 = no, 1 = yes | 1 if I was late to start my day (arrived after the planned start time) |

**Inputs (the evening before):** date, weekday, day_type, dinner_type, dinner_time, caffeine_night
**Outcomes (the next morning):** bed_type, wake_time, sleep_hrs, hrs_dinner_to_bed, sleep_quality, snoozed, late

**Rules I follow when recording:**
- One row per day. If I miss a day, the row stays and the cells are left blank.
- I log every morning at the same time, so I don't reconstruct from memory.
- All times use the 24-hour format.
- Data collection started on 19 October 2026.

## How it works:

Each morning I add a new row to the Excel sheet. Dropdowns keep the categories consistent, and formulas calculate `weekday`, `sleep_hrs` and `hrs_dinner_to_bed`. I then export the sheet to CSV and commit both files to GitHub, so the repository has a dated record of my data collection.


## Instructions for use

1. Clone the repository: `git clone https://github.com/Marcelaspoli/DCP_Project.git`
2. Open `data/sleep_habits.csv` for the raw data, or `DCP_dataset.xlsx` for the spreadsheet version with dropdowns and formulas.
3. Run the analysis: `python main.py`


## Interactive Interface

The project includes a menu-based desktop application developed using Python and Tkinter. It allows users to explore the dataset, filter and export records, interact with graphs and view the findings for each research question.
The interface uses Pandas for data processing and Matplotlib for visualisation.
### How to run 
Install the required dependencies:
```
pip install -r requirements.txt
```
Make sure Tkinter is available in your Python installation and run:
```
python app.py
```
![Interactive Interface](images/interface.png)

## Findings
Throughout this project, I explored how my eating habits, caffeine consumption and daily routine relate to my sleep and morning behaviour. I found that consuming caffeine at night was associated with falling asleep approximately 69 minutes later and experiencing slightly worse sleep quality. Home-cooked meals were also associated with better sleep quality compared to fast food.

The correlation analysis showed that my daily routine was one of the most relevant factors linked to snoozing and being late. University days had the strongest positive correlation with snoozing, while snoozing itself was the factor most closely linked to lateness. Surprisingly, sleep duration and sleep quality had very little correlation with being late.

Overall, the project helped me identify patterns in my lifestyle and understand that my sleeping habits and morning behaviour are associated with a combination of factors rather than a single one.

# List of files in the project

| Files | Source |
|-----------|-----------|
| README.md | Self written |
| requirements.txt | Required dependencies |
| DCP_dataset.xlsx | Self written (spreadsheet with dropdowns and formulas) |
| data/sleep_habits.csv | Self written (CSV export of the spreadsheet) |
| images/ | Graphs based on data created by mathplotlib |
| Q1.py | Self written |
| Q2.py | Self written |
| Q3.py | Self written |
| Q4.py | Self written |
| Q5.py | Self written |
| app.py | Self written (interface)|

## References
My own daily routine.

## What I am most proud of in the assignment
I am most proud of having developed a complete data analysis project using data that I collected myself. I was able to turn everyday observations into a structured dataset, formulate meaningful questions and use programming and statistical methods to investigate them.

I am also proud of how much more comfortable and independent I became with Python throughout the assignment. Instead of simply working with an existing dataset, I went through the entire process, from data collection and preparation to analysis, visualisation and interpretation. The project allowed me to apply what I learned in class and with my own independent studies to something personally relevant and gain insights that could help me improve my daily habits.

## What I learned
During this assignment, I developed my skills in Python, Pandas and Matplotlib. I learned how to collect, clean, transform and analyse real-world data, handle time values across midnight, group categorical data and create graphs to communicate my findings.

I also learned how to use correlation analysis to identify relationships between variables and how important data cleaning is to obtaining accurate results. Most importantly, I learned that data can challenge my initial assumptions and that identifying a correlation does not necessarily mean that one variable causes another.


<img width="4978" height="3508" alt="IMG_1581" src="https://github.com/user-attachments/assets/26129de1-fa21-4efb-a446-674d916e9db0" />
