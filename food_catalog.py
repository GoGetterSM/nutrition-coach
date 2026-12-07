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

    def add_food(self, name, protein, carbs, fat, calories):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Food name must be a non-empty string.")

        name = name.strip()

        for existing_name in self.foods:
            if existing_name.strip().casefold() == name.casefold():
                raise ValueError(f"Food '{name}' already exists.")

        nutrients = {
            "protein": protein,
            "carbs": carbs,
            "fat": fat,
            "calories": calories
        }

        for nutrient, value in nutrients.items():
            if not isinstance(value, (int, float)) or value < 0:
                raise ValueError(
                    f"{nutrient.capitalize()} must be a non-negative number."
                )

        self.foods[name] = nutrients
        self.save()
