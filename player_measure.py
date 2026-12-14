"""Part 2: the player's size and position, and scaling the shapes."""
import cv2
import numpy as np


def tallest(boxes):
    """The player is the tallest box. None if there is no box."""
    return max(boxes, key=lambda b: b[3] - b[1], default=None)


def make_hole(lines, box, size):
    """Draw a shape so that it matches the player's height and position."""
    x1, y1, x2, y2 = box
    height = y2 - y1
    middle = (x1 + x2) / 2

    def pixel(point):  # from "body heights" to pixels
        return int(middle + point[0] * height), int(y2 - point[1] * height)

    hole = np.zeros(size, np.uint8)
    for start, end in lines:
        cv2.line(hole, pixel(start), pixel(end), 1, int(0.17 * height))
    cv2.circle(hole, pixel((0, 0.9)), int(0.11 * height), 1, -1)
    return hole
