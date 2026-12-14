"""The steps of one round."""
from body_shape import BodyShape, problem
from fit_scorer import fit_score
from labs import detect, person_prob
from player_measure import tallest
from pose_copy import copy_hole
from wall import draw_wall, write


def stand(camera):
    """Wait until every player is measured. Gives the boxes and picture size."""
    while True:
        for areas, _ in camera.timer(3):
            camera.show(areas, "Stand straight, whole body in view")
        boxes = [tallest(detect(area)) for area in areas]
        if all(boxes):
            return boxes, areas[0].shape[:2]


def copy_holes(camera, boxes):
    """Player 1 makes a shape. It becomes the hole for both halves."""
    body = BodyShape()
    for areas, _ in camera.timer(5):
        mask = body.update(person_prob(areas[0]))
        camera.show(areas, "Player 1: make a shape and hold it")
    hole = copy_hole(mask, boxes[0], boxes[1])
    return [hole, hole]


def play_round(camera, replay, boxes, holes, title, seconds):
    bodies = [BodyShape() for _ in boxes]
    for areas, progress in camera.timer(seconds):
        masks = [body.update(person_prob(a)) for body, a in zip(bodies, areas)]
        areas = [draw_wall(a, h, b, progress)
                 for a, h, b in zip(areas, holes, boxes)]
        for area, mask in zip(areas, masks):
            write(area, problem(mask), 2)
        replay.add(camera.show(areas, title))
    scores = [fit_score(mask, hole) for mask, hole in zip(masks, holes)]
    return scores, areas
