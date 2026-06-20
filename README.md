# Emotion Diary Analyzer

A command-line application for tracking daily emotions, analysing behavioural patterns, and setting data-driven goals to improve emotional well-being.

## Overview

Most mood-tracking apps stop at logging how you feel. This project goes a step further: it links emotions to the **behaviours** they trigger (e.g. "anxious → doomscrolling"), surfaces the most frequent emotion–behaviour patterns each month, and lets the user set a concrete goal to replace an unwanted behaviour with a healthier one — then automatically checks progress against that goal the following month.

## Key Features

- **User accounts** — simple username/password registration and login, with each user's records kept separate
- **Daily emotion logging** — records an emotion keyword, the reason behind it, and the resulting behaviour, with input validation (date format, required fields, daily limit of 5 entries)
- **Statistics engine**
  - 7-day emotion trend and distribution
  - Top 3 most frequent behaviours each month, with their underlying reasons
  - Full monthly report generation
- **Goal-setting and follow-up loop** — the standout feature of this project:
  1. After viewing a monthly report, the user picks one frequent behaviour to reduce and defines a replacement behaviour
  2. The app records the baseline counts for both behaviours
  3. The following month, it automatically re-counts both behaviours and reports whether the target behaviour decreased and whether the replacement behaviour increased — closing the loop between reflection and actual behaviour change

## My Contribution

This was an individual project — I designed and implemented the full application independently, including the data model, validation logic, statistics engine, and the goal-setting/follow-up feature.

## Tech Stack

Python 3 (standard library only — `json`, `os`, `datetime`, `uuid`). No external dependencies or database; data is persisted locally as JSON files (`users.json`, `records.json`, `goals.json`).

## How to Run

```bash
python main.py
```

Follow the on-screen menu to register/log in, add emotion records, view statistics, and generate monthly reports.

## Project Structure

```
.
├── main.py                  # CLI entry point and application flow
├── user.py                  # User account and record management
├── emotion_record.py        # Emotion record model and validation
├── emotion_statistics.py    # Trend, distribution, and monthly statistics
├── utils/
│   ├── file_handler.py      # JSON read/write for users, records, goals
│   └── validator.py         # Input validation (dates, usernames, fields)
├── data/                    # Local JSON data storage (created at runtime)
└── tests/
```
