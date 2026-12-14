"""The game. Run: python main.py [1 | 2 | copy]"""
import sys

from camera import Camera
from fit_scorer import passed
from game_design import SHAPES, Game
from player_measure import make_hole
from replay import Replay
from report import ask_consent, write_report
from rounds import copy_holes, play_round, stand
from two_players import winner


def finish():
    if consent:
        replay.save()
    write_report(history)
    sys.exit("Game over")


mode = sys.argv[1] if len(sys.argv) > 1 else "1"
consent = ask_consent()
game, replay, history = Game(), Replay(), []
camera = Camera(1 if mode == "1" else 2, finish)

while game.lives > 0:
    boxes, size = stand(camera)
    if mode == "copy":
        name, holes = "Copy", copy_holes(camera, boxes)
    else:
        name = game.shape()
        holes = [make_hole(SHAPES[name], box, size) for box in boxes]
    title = f"Level {game.level}  Lives {game.lives}"
    scores, areas = play_round(camera, replay, boxes, holes, title, game.seconds())
    if mode == "copy":
        score, text = scores[1], f"Player 2: {scores[1]}%"
    elif mode == "2":
        score, text = max(scores), f"{scores[0]}% - {scores[1]}%  {winner(*scores)}"
    else:
        score, text = scores[0], f"Fit {scores[0]}%"
    history.append((name, score))
    replay.end_round(score)
    game.finish_round(passed(score))
    for _ in camera.timer(3):
        camera.show(areas, text)
finish()
