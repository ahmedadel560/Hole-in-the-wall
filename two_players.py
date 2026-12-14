"""Part 6: two players at once, side by side."""
import numpy as np


def split(frame):
    """Cut the picture into a left half and a right half."""
    middle = frame.shape[1] // 2
    left = frame[:, :middle]
    right = frame[:, middle:]
    return [left, right]


def join(halves):
    """Put the two halves next to each other again."""
    return np.hstack(halves)


def winner(score1, score2):
    """The higher score wins."""
    if score1 > score2:
        return "Player 1 wins"
    if score2 > score1:
        return "Player 2 wins"
    return "Draw"
