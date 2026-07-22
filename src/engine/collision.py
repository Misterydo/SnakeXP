"""Collision helpers kept separate for future game modes."""


def point_in_points(point, points):
    return point in points


def outside_grid(point, width, height):
    return point[0] < 0 or point[1] < 0 or point[0] >= width or point[1] >= height
