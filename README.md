# SnakeXP

SnakeXP is a lightweight, nostalgic Snake foundation targeting Windows XP with
Python 3.4 and Pygame 1.9.6.

## Run

```bash
python main.py
```

## Current foundation

- 640x480 window with a centered 30x20 grid of 16x16 cells.
- Tick-based Snake movement at 10 moves per second.
- JSON save data in `data/save.json`.
- JSON achievement progress in `data/achievements.json`.
- Text map loading from `assets/maps/*.txt` where `#` is a wall and `.` is empty.
- Dynamic skin folders under `assets/skins/<skin_id>/` with `skin.json` and optional PNG sprites.

## Skin format

```json
{
  "name": "Matrix",
  "author": "You",
  "unlock_condition": "achievement_100_food",
  "speed_multiplier": 1.0
}
```

Optional files in the same folder include `head.png`, `body.png`, `tail.png`,
`food.png`, and `background.png`.
