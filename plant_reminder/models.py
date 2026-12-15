"""Data model for a plant."""
from dataclasses import dataclass, field, asdict
from datetime import date, timedelta
from typing import List, Optional


@dataclass
class Plant:
    name: str
    water_every_days: int
    fertilize_every_days: int = 30
    location: str = ""
    last_watered: Optional[str] = None      # ISO date string
    last_fertilized: Optional[str] = None
    history: List[dict] = field(default_factory=list)

    def __post_init__(self):
        if not self.name.strip():
            raise ValueError("Plant name cannot be empty")
        if self.water_every_days <= 0 or self.fertilize_every_days <= 0:
            raise ValueError("Intervals must be positive numbers of days")

    # --- care actions -------------------------------------------------
    def water(self, on: Optional[date] = None) -> None:
        on = on or date.today()
        self.last_watered = on.isoformat()
        self.history.append({"action": "watered", "date": self.last_watered})

    def fertilize(self, on: Optional[date] = None) -> None:
        on = on or date.today()
        self.last_fertilized = on.isoformat()
        self.history.append({"action": "fertilized", "date": self.last_fertilized})

    # --- schedule -----------------------------------------------------
    @staticmethod
    def _next(last: Optional[str], every: int) -> date:
        if last is None:
            return date.today()          # never done -> due now
        return date.fromisoformat(last) + timedelta(days=every)

    def next_watering(self) -> date:
        return self._next(self.last_watered, self.water_every_days)

    def next_fertilizing(self) -> date:
        return self._next(self.last_fertilized, self.fertilize_every_days)

    # --- serialisation ------------------------------------------------
    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Plant":
        return cls(**data)
