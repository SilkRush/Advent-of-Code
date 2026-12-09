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
    house: dict[tuple[int, int], int] = {}
    x: int = 0
    y: int = 0

    house[0, 0] = 1

    for char in data:
        dx, dy = move(char)
        x += dx
        y += dy
        house[x, y] = house.get((x, y), 0) + 1
    print(f"House: {house}")
    return len(house)


data = file_read("real-input.txt")
result = deliver(data)
print(data)
print(result)
