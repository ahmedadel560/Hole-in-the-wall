"""Part 3: the score, and a fair limit for passing."""
import cv2
import numpy as np

PASS_LIMIT = 75  # the score needed to pass


def fit_score(mask, hole):
    """Score from 0 to 100. The soft mask counts unsure pixels only partly."""
    rows = np.nonzero(hole)[0]
    edge = int(0.07 * (rows.max() - rows.min()))  # scales with the player
    core = cv2.erode(hole, np.ones((edge, edge), np.uint8))  # thin middle

    inside = np.sum(mask * hole) / max(np.sum(mask), 1)  # player in the hole
    covered = np.sum(mask * core) / max(np.sum(core), 1)  # pose really made
    return int(100 * inside * covered)


def passed(score):
    return score >= PASS_LIMIT
