"""JSON file persistence for plants."""
import json
import os
from typing import Dict

from .models import Plant

DEFAULT_PATH = os.environ.get("PLANT_DB", "plants.json")


class PlantStore:
    def __init__(self, path: str = DEFAULT_PATH):
        self.path = path
        self.plants: Dict[str, Plant] = {}
        self.load()

    @staticmethod
    def _key(name: str) -> str:
        return name.strip().lower()

    def load(self) -> None:
        if not os.path.exists(self.path):
            self.plants = {}
            return
        with open(self.path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        self.plants = {self._key(p["name"]): Plant.from_dict(p) for p in raw}

    def save(self) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([p.to_dict() for p in self.plants.values()], f, indent=2)

    def add(self, plant: Plant) -> None:
        key = self._key(plant.name)
        if key in self.plants:
            raise ValueError(f"A plant named '{plant.name}' already exists")
        self.plants[key] = plant
        self.save()

    def get(self, name: str) -> Plant:
        try:
            return self.plants[self._key(name)]
        except KeyError:
            raise KeyError(f"No plant named '{name}'") from None

    def remove(self, name: str) -> None:
        self.get(name)
        del self.plants[self._key(name)]
        self.save()

    def all(self):
        return sorted(self.plants.values(), key=lambda p: p.name.lower())
