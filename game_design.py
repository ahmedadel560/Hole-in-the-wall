"""Part 5: the shapes, levels and lives."""

# Points are (x, y) in "body heights": x from the middle, y up from the feet.
BODY = [((-0.04, 0.75), (-0.04, 0.47)), ((0.04, 0.75), (0.04, 0.47))]
LEGS = [((0, 0.47), (-0.1, 0)), ((0, 0.47), (0.1, 0))]
WIDE_LEGS = [((0, 0.47), (-0.3, 0)), ((0, 0.47), (0.3, 0))]


def arms(left, right):
    return [((0, 0.73), left), ((0, 0.73), right)]


SHAPES = {
    "Stand": BODY + LEGS + arms((-0.18, 0.42), (0.18, 0.42)),
    "T": BODY + LEGS + arms((-0.45, 0.73), (0.45, 0.73)),
    "Y": BODY + LEGS + arms((-0.3, 1.1), (0.3, 1.1)),
    "One arm up": BODY + LEGS + arms((-0.18, 0.42), (0.12, 1.15)),
    "Star": BODY + WIDE_LEGS + arms((-0.4, 1.0), (0.4, 1.0)),
}


class Game:
    def __init__(self):
        self.level = 1
        self.lives = 3

    def shape(self):
        names = list(SHAPES)
        return names[(self.level - 1) % len(names)]

    def seconds(self):
        return max(3, 8 - self.level)  # a faster wall at every level

    def finish_round(self, success):
        if success:
            self.level += 1
        else:
            self.lives -= 1
