"""Part 8: saves a replay of the best fit."""
from collections import deque

import cv2


class Replay:
    def __init__(self):
        self.frames = deque(maxlen=60)  # the current round
        self.best_frames = []
        self.best_score = -1

    def add(self, frame):
        self.frames.append(frame.copy())

    def end_round(self, score):
        if score > self.best_score:
            self.best_score = score
            self.best_frames = list(self.frames)
        self.frames.clear()

    def save(self, path="best_fit.mp4"):
        if not self.best_frames:
            return
        height, width = self.best_frames[0].shape[:2]
        codec = cv2.VideoWriter_fourcc(*"mp4v")
        video = cv2.VideoWriter(path, codec, 10, (width, height))
        for frame in self.best_frames:
            video.write(frame)
        video.release()
