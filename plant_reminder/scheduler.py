"""Works out which plants need care."""
from datetime import date
from typing import List, Optional, Tuple

from .models import Plant


def due_tasks(plants, today: Optional[date] = None) -> List[Tuple[str, str, int]]:
    """Return (plant name, task, days overdue) for every task due on or before today."""
    today = today or date.today()
    tasks = []
    for p in plants:
        for task, nxt in (("water", p.next_watering()), ("fertilize", p.next_fertilizing())):
            if nxt <= today:
                tasks.append((p.name, task, (today - nxt).days))
    # most overdue first
    return sorted(tasks, key=lambda t: -t[2])


def describe(days_overdue: int) -> str:
    if days_overdue == 0:
        return "due today"
    return f"OVERDUE by {days_overdue} day{'s' if days_overdue != 1 else ''}"
