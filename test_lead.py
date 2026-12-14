"""Part 9: test poses, right answers, results.

Run: python test_lead.py "dark room"
S = measure the standing player, SPACE = take a pose, Q = stop.
"""
import csv
import sys

import cv2

from fit_scorer import fit_score, passed
from game_design import SHAPES
from labs import detect, person_prob
from player_measure import make_hole, tallest
from wall import draw_wall, write

condition = sys.argv[1] if len(sys.argv) > 1 else "normal"
camera = cv2.VideoCapture(0)
names = list(SHAPES)
box, results = None, []

while len(results) < 30:
    ok, frame = camera.read()
    if not ok:
        break
    name = names[len(results) % len(names)]
    view = frame.copy()
    if box:
        hole = make_hole(SHAPES[name], box, frame.shape[:2])
        view = draw_wall(view, hole, box, 1)
    write(view, f"Pose {len(results) + 1}/30: {name}")
    cv2.imshow("Test", view)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    if key == ord("s"):
        box = tallest(detect(frame))
    if key == ord(" ") and box:
        write(view, "By eye: P = pass, F = fail", 2)
        cv2.imshow("Test", view)
        answer = cv2.waitKey(0) & 0xFF  # decide BEFORE seeing the score
        if answer in (ord("p"), ord("f")):
            score = fit_score(person_prob(frame), hole)
            agree = passed(score) == (answer == ord("p"))
            results.append([condition, name, chr(answer), score, int(agree)])

with open("results.csv", "a", newline="") as file:
    csv.writer(file).writerows(results)
if results:
    agreed = sum(row[4] for row in results)
    print(f"{condition}: the program agrees {agreed}/{len(results)} times")
