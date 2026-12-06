import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = text.split(",")
        try:
            raw_x, raw_y, raw_z = parts
        except ValueError:
            print("Invalid syntax")
            continue
        numbers: list[float] = []
        try:
            for part in (raw_x, raw_y, raw_z):
                numbers.append(float(part))
        except ValueError as e:
            print(f"Error on parameter '{part}': {e}")
            continue
        return numbers[0], numbers[1], numbers[2]


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    values = get_player_pos()
    print(f"Got a first tuple: {values}")
    x1, y1, z1 = values
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    res = math.sqrt((x1)**2 + (y1)**2 + (z1)**2)
    print(f"Distance to center: {round(res, 4)}\n")

    print("Get a second set of coordinates")
    values = get_player_pos()
    x2, y2, z2 = values
    res = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance between the 2 sets of coordinates: {round(res, 4)}")
