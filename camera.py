"""Lab 1: the camera, the live loop and the window."""
import sys
import time

import cv2

from two_players import join, split
from wall import write


class Camera:
    def __init__(self, players, on_quit):
        self.players = players
        self.on_quit = on_quit
        self.video = cv2.VideoCapture(0)
        self.video.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.video.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    def timer(self, seconds):
        """Give the pictures (one for each player) and the progress 0..1."""
        start = time.time()
        while (now := time.time() - start) < seconds:
            ok, frame = self.video.read()
            if not ok:
                sys.exit("No camera")
            frame = cv2.flip(frame, 1)  # like a mirror
            areas = split(frame) if self.players == 2 else [frame]
            yield areas, now / seconds

    def show(self, areas, text):
        screen = join(areas) if self.players == 2 else areas[0].copy()
        write(screen, text)
        cv2.imshow("Hole in the Wall", screen)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            self.on_quit()
        return screen
