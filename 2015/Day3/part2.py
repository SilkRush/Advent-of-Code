def file_read(filename: str) -> str:
    result = ""
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            result += line
    return result


def move(direction: str) -> tuple[int, int]:
    if direction == "^":
        return -1, 0
    elif direction == "v":
        return 1, 0
    elif direction == ">":
        return 0, 1
    elif direction == "<":
        return 0, -1
    else:
        raise KeyError("invalid move")


def deliver(data: str) -> int:
    santa: dict[tuple[int, int], int] = {}
    robo: dict[tuple[int, int], int] = {}

    sx: int = 0
    sy: int = 0
    rx: int = 0
    ry: int = 0

    santa[0, 0] = 1
    robo[0, 0] = 0

    for i, char in enumerate(data):
        dx, dy = move(char)
        if i % 2:
            rx += dx
            ry += dy
            robo[rx, ry] = robo.get((rx, ry), 0) + 1
        else:
            sx += dx
            sy += dy
            santa[sx, sy] = santa.get((sx, sy), 0) + 1

    return len(santa | robo)


data = file_read("real-input.txt")
result = deliver(data)
print(data)
print(result)
