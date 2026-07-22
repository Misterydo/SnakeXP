"""Small JSON save manager compatible with Python 3.4."""

import json
import os

DEFAULT_SAVE = {
    "high_score": 0,
    "coins": 0,
    "xp": 0,
    "games_played": 0,
    "selected_skin": "classic",
    "selected_map": "classic"
}


class SaveManager(object):
    def __init__(self, data_dir):
        self.data_dir = data_dir
        self.save_path = os.path.join(data_dir, "save.json")
        if not os.path.isdir(data_dir):
            os.makedirs(data_dir)

    def load_save(self):
        data = dict(DEFAULT_SAVE)
        if os.path.exists(self.save_path):
            f = open(self.save_path, "r")
            try:
                loaded = json.load(f)
                if isinstance(loaded, dict):
                    data.update(loaded)
            finally:
                f.close()
        else:
            self.save(data)
        return data

    def save(self, data):
        f = open(self.save_path, "w")
        try:
            json.dump(data, f, indent=2, sort_keys=True)
        finally:
            f.close()
