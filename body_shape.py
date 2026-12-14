"""Part 1: the player's mask, smoothing, and its problems."""
from collections import deque

import numpy as np


class BodyShape:
    def __init__(self):
        self.masks = deque(maxlen=5)  # the last 5 masks

    def update(self, prob):
        """Lab 7: average the last masks so the shape stays steady."""
        self.masks.append(prob)
        return np.mean(self.masks, axis=0)


def problem(mask):
    """Say what is wrong with the mask, or return an empty text."""
    sure = np.sum(mask > 0.8)
    unsure = np.sum((mask > 0.2) & (mask <= 0.8))
    if sure < 0.02 * mask.size:
        return "No player found"
    if unsure > 0.5 * sure:
        return "Bad light: the shape is unsure"
    return ""
