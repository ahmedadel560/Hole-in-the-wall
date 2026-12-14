"""Part 10: the report, limits, risks and consent."""

LIMITS = [
    "The network is less sure about faces, hair and bad light.",
    "Each player needs their whole body in view, about 3 metres from the camera.",
    "In two player mode each player must stay in their own half.",
]
RISKS = [
    "Keep the floor clear so nobody trips.",
    "Players join by choice.",
    "No video is kept unless the players agree.",
]


def ask_consent():
    print("Keep the floor clear. You play by choice.")
    return input("Do all players agree to save a replay? (y/n): ").lower() == "y"


def write_report(rounds, path="report.md"):
    """rounds is a list of (shape, score) pairs."""
    lines = ["# Hole in the Wall report", "", "## Rounds"]
    lines += [f"- {shape}: {score}%" for shape, score in rounds]
    lines += ["", "## Limits"] + [f"- {text}" for text in LIMITS]
    lines += ["", "## Risks and care"] + [f"- {text}" for text in RISKS]
    with open(path, "w") as file:
        file.write("\n".join(lines) + "\n")
