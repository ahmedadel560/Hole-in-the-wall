"""Part 7: one player makes a shape, and the other must match it."""
import cv2
import numpy as np


def copy_hole(mask, box_from, box_to):
    """Turn player 1's body into a hole that fits player 2's size."""
    scale = (box_to[3] - box_to[1]) / (box_from[3] - box_from[1])
    old_x = (box_from[0] + box_from[2]) / 2
    new_x = (box_to[0] + box_to[2]) / 2
    move = np.float32([[scale, 0, new_x - scale * old_x],
                       [0, scale, box_to[3] - scale * box_from[3]]])
    body = (mask > 0.5).astype(np.uint8)
    body = cv2.warpAffine(body, move, (body.shape[1], body.shape[0]))
    margin = np.ones((25, 25), np.uint8)  # make the hole a little bigger
    return cv2.dilate(body, margin)
