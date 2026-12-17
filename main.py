"""One line: a bug report title that incriminates its reporter."""
# The culprit, helpfully, is me.
parts = [
    "Bug: prod DB wipes when I press the big red button I labeled ",
    "DO NOT PRESS — I pressed it twice to confirm it wasn't decorative.",
]
line = "".join(parts)
assert len(line) <= 140
assert "\n" not in line
if __name__ == "__main__":
    print(line)
