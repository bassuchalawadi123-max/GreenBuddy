[README.md](https://github.com/user-attachments/files/36367858/README.md)
# 🌱 Plant Care Reminder

A command-line application that helps you keep your plants alive by tracking
when each plant needs watering and fertilizing, and reminding you when care is due.

## Features
- Add plants with custom watering and fertilizing intervals
- Record watering / fertilizing events
- See which plants are due or overdue today
- Remove plants and view full care history
- Data stored locally in a JSON file (no internet needed)

## Requirements
- Python 3.8+ (no external packages)

## Usage
```bash
python -m plant_reminder add "Money Plant" --water 3 --fertilize 30 --location "Balcony"
python -m plant_reminder list
python -m plant_reminder water "Money Plant"
python -m plant_reminder fertilize "Money Plant"
python -m plant_reminder due
python -m plant_reminder history "Money Plant"
python -m plant_reminder remove "Money Plant"
```

## Running tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
```
plant-care-reminder/
├── plant_reminder/
│   ├── __init__.py
│   ├── __main__.py     # entry point
│   ├── models.py       # Plant data model
│   ├── storage.py      # JSON persistence
│   ├── scheduler.py    # due-date logic
│   └── cli.py          # command-line interface
├── tests/
│   └── test_reminder.py
└── README.md
```
