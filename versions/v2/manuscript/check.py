#!/usr/bin/env python3
"""Check finite prefixes of the alternating square-spiral queens game."""

import argparse
from itertools import islice
from pathlib import Path


OPENING = (0, 9, 2, 15, 18, 21, 28, 31, 38, 47, 52, 61, 68, 75)


def spiral():
    x_pos = y_pos = 0
    yield x_pos, y_pos
    length = 1
    while True:
        for step_x, step_y in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            for _ in range(length):
                x_pos += step_x
                y_pos += step_y
                yield x_pos, y_pos
            if step_y:
                length += 1


def play(turns):
    points = []
    used = set()
    projections = [[set() for _ in range(4)] for _ in range(2)]
    moves = []
    board = spiral()
    for turn in range(turns):
        color = turn % 2
        forbidden = projections[1 - color]
        label = 0
        while True:
            if label == len(points):
                x_pos, y_pos = next(board)
                points.append((x_pos, y_pos, x_pos + y_pos, x_pos - y_pos))
            keys = points[label]
            if label not in used and all(key not in values for key, values in zip(keys, forbidden)):
                used.add(label)
                for key, values in zip(keys, projections[color]):
                    values.add(key)
                moves.append((label, keys[:2]))
                break
            label += 1
    return moves


def scheduled_point(turn):
    prefix = ((0, 0), (2, -1), (1, 1), (-1, 2), (-2, 0), (-1, -2))
    if turn < 6:
        return prefix[turn]
    radius, slot = divmod(turn + 6, 4)
    parity = radius % 2
    column = 3 * parity - 1
    return ((radius, parity), (column, radius), (-radius, parity), (column, -radius))[slot]


def black_formula(index):
    if index < 3:
        return (0, 2, 18)[index]
    radius, slot = divmod(index + 3, 2)
    parity = radius % 2
    start = (2 * radius - 1) ** 2
    return start + (5 * radius - 1 - parity if slot else radius - 1 + parity)


def red_formula(index):
    if index < 3:
        return (9, 15, 21)[index]
    radius, slot = divmod(index + 3, 2)
    column = 3 * (radius % 2) - 1
    start = (2 * radius - 1) ** 2
    return start + (7 * radius - 1 + column if slot else 3 * radius - 1 - column)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--black-b-file", type=Path, help="optional OEIS A395348 b-file")
    parser.add_argument("--red-b-file", type=Path, help="optional OEIS A395349 b-file")
    args = parser.parse_args()
    moves = play(512)
    labels = tuple(label for label, _ in islice(moves, 14))
    require(labels == OPENING, f"Opening labels differ: {labels}")
    for turn, (_, point) in enumerate(moves):
        require(point == scheduled_point(turn), f"Coordinate differs at turn {turn}")
    print("Opening labels (turns 0–13):", *labels)
    print("Greedy coordinates: turns 0–511.")
    samples = []
    for color, name, formula, lower, constant, source in (
        (0, "Black", black_formula, 2, 34, args.black_b_file),
        (1, "Red", red_formula, 0, 38, args.red_b_file),
    ):
        labels = [label for label, _ in moves[color::2]]
        for index, label in enumerate(labels):
            require(formula(index) == label, f"{name} label differs at n={index}")
        for index in range(lower, len(labels) - 4):
            require(labels[index + 4] - labels[index] == 8 * index + constant,
                    f"{name} four-lag difference at n={index}")
        if not color:
            require((labels[4] - labels[0], labels[5] - labels[1]) == (38, 50), "Boundary differences")
        print(f"{name} label formula: n=0–255; four-lag check: n={lower}–251.")
        if source:
            rows = [tuple(map(int, row.split())) for line in source.read_text().splitlines()
                    if (row := line.partition("#")[0].strip())]
            require(len(rows) == 20000, f"Expected 20000 rows; got {len(rows)}")
            for index, row in enumerate(rows):
                require(row == (index, formula(index)), f"{name} b-file differs at n={index}")
            print(f"OEIS A{395348 + color} b-file agrees with the {name} label formula: n=0–19999.")
            labels = [row[1] for row in rows]
        samples.append(labels)
        residual = (18, 17, 12, 11) if color else (8, 9, 10, 11)
        for n in range(lower, len(labels)):
            require(2 * labels[n] - 2 * n**2 - (9 + 2 * color) * n == residual[n % 4],
                    f"{name} residue differs at n={n}")
        print(f"{name} periodic remainder agrees for n={lower}–{len(labels)-1}.")
    mixed = [3 * a + b for a, b in zip(*samples)]
    for n in range(2, len(mixed) - 2):
        require(mixed[n + 2] - mixed[n] == 16 * n + 54, f"Mixed lag differs at n={n}")
    print(f"3a+b has two-step difference 16n+54 for n=2–{len(mixed)-3}.")


if __name__ == "__main__":
    main()
