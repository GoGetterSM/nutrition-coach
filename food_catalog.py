import json
from pathlib import Path


class FoodCatalog:

    def __init__(self, file_path="foods.json"):
        self.file_path = Path(file_path)
        self.foods = {}
        self.load()

    def load(self):
        if self.file_path.exists():
            with self.file_path.open("r") as f:
                self.foods = json.load(f)

    def save(self):
        with self.file_path.open("w") as f:
            json.dump(self.foods, f, indent=4)