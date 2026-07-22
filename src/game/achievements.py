"""JSON-backed achievement progress."""

import json
import os

DEFAULT_ACHIEVEMENTS = {
    "foods_eaten": 0,
    "best_survival_seconds": 0,
    "achievement_10_food": False,
    "achievement_100_food": False,
    "achievement_score_25": False,
    "achievement_survive_60": False
}


class AchievementManager(object):
    def __init__(self, path):
        self.path = path
        self.data = self.load()

    def load(self):
        data = dict(DEFAULT_ACHIEVEMENTS)
        if os.path.exists(self.path):
            f = open(self.path, "r")
            try:
                loaded = json.load(f)
                if isinstance(loaded, dict):
                    data.update(loaded)
            finally:
                f.close()
        else:
            self.save(data)
        return data

    def save(self, data=None):
        if data is None:
            data = self.data
        directory = os.path.dirname(self.path)
        if directory and not os.path.isdir(directory):
            os.makedirs(directory)
        f = open(self.path, "w")
        try:
            json.dump(data, f, indent=2, sort_keys=True)
        finally:
            f.close()

    def add_food(self, amount):
        self.data["foods_eaten"] = self.data.get("foods_eaten", 0) + amount
        self.refresh_unlocks()
        self.save()

    def update_after_game(self, score, survival_seconds):
        if survival_seconds > self.data.get("best_survival_seconds", 0):
            self.data["best_survival_seconds"] = survival_seconds
        if score >= 25:
            self.data["achievement_score_25"] = True
        if survival_seconds >= 60:
            self.data["achievement_survive_60"] = True
        self.refresh_unlocks()
        self.save()

    def refresh_unlocks(self):
        foods = self.data.get("foods_eaten", 0)
        if foods >= 10:
            self.data["achievement_10_food"] = True
        if foods >= 100:
            self.data["achievement_100_food"] = True
