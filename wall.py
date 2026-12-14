"""Part 4: drawing the wall and making it arrive."""
import cv2
import numpy as np


def bricks(height, width):
    wall = np.full((height, width, 3), (60, 90, 170), np.uint8)
    for row, y in enumerate(range(0, height, 30)):
        cv2.line(wall, (0, y), (width, y), (170, 180, 190), 2)
        for x in range((row % 2) * 40, width, 80):
            cv2.line(wall, (x, y), (x, y + 30), (170, 180, 190), 2)
    return wall


def draw_wall(frame, hole, box, progress):
    """progress goes from 0 (far away) to 1 (the wall arrived)."""
    height, width = hole.shape
    center = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
    grow = cv2.getRotationMatrix2D(center, 0, 0.3 + 0.7 * progress)
    solid = 1 - hole.astype(np.float32)
    alpha = cv2.warpAffine(solid, grow, (width, height))[..., None] * 0.75
    mixed = frame * (1 - alpha) + bricks(height, width) * alpha  # alpha blending
    return mixed.astype(np.uint8)


def write(frame, text, line=1):
    """Lab 1: write on the frame, with a dark edge so it is easy to read."""
    place = (20, 45 * line)
    cv2.putText(frame, text, place, cv2.FONT_HERSHEY_DUPLEX, 1, (0, 0, 0), 5)
    cv2.putText(frame, text, place, cv2.FONT_HERSHEY_DUPLEX, 1, (0, 255, 255), 2)
