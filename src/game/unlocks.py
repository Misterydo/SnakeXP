"""Unlock checks for skins, maps, and future minigames."""


def is_unlocked(condition, achievements):
    if not condition:
        return True
    if condition == "always":
        return True
    return bool(achievements.get(condition, False))
