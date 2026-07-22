"""Dynamic skin loading.

Each skin lives in assets/skins/<skin_id>/ with a skin.json file and optional
16x16 PNG sprites named head.png, body.png, tail.png, food.png, background.png.
"""

import json
import os

import pygame


class SkinLoader(object):
    def __init__(self, skins_dir):
        self.skins_dir = skins_dir
        self.skins = {}

    def load_skins(self):
        self.skins = {}
        if not os.path.isdir(self.skins_dir):
            os.makedirs(self.skins_dir)
        for skin_id in os.listdir(self.skins_dir):
            path = os.path.join(self.skins_dir, skin_id)
            if os.path.isdir(path):
                skin = self.load_skin(skin_id, path)
                if skin:
                    self.skins[skin_id] = skin
        if "classic" not in self.skins:
            self.skins["classic"] = self.create_classic_skin()
        return self.skins

    def load_skin(self, skin_id, path):
        json_path = os.path.join(path, "skin.json")
        if not os.path.exists(json_path):
            return None
        f = open(json_path, "r")
        try:
            meta = json.load(f)
        finally:
            f.close()
        skin = self.create_classic_skin()
        skin["id"] = skin_id
        skin["meta"].update(meta)
        for key in ("head", "body", "tail", "food", "background"):
            image_path = os.path.join(path, key + ".png")
            if os.path.exists(image_path):
                image = pygame.image.load(image_path).convert_alpha()
                skin[key] = pygame.transform.scale(image, (16, 16))
        return skin

    def create_classic_skin(self):
        return {
            "id": "classic",
            "meta": {
                "name": "Classic",
                "author": "SnakeXP",
                "unlock_condition": "always",
                "speed_multiplier": 1.0
            },
            "head": None,
            "body": None,
            "tail": None,
            "food": None,
            "background": None
        }

    def get_skin(self, skin_id):
        if skin_id in self.skins:
            return self.skins[skin_id]
        return self.skins.get("classic", self.create_classic_skin())
