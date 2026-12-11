def read_data(filename: str) -> list[tuple[str, str, str]]:
    result: list[tuple[str, str, str]] = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            instruction, start, connector, end = line.strip().rsplit(maxsplit=3)
            result.append((instruction, start, end))
    return result


def create_grid(rows: int, cols: int) -> dict[tuple[int, int], int]:
    grid: dict[tuple[int, int], bool] = {
        (x, y): 0 for x in range(rows) for y in range(cols)
    }
    return grid


def lighting(grid: dict[tuple[int, int], int], data: list[tuple[str, str, str]]):
    for instruction, start, end in data:
        x_start, y_start = start.split(",")
        x_start = int(x_start)
        y_start = int(y_start)

        x_end, y_end = end.split(",")
        x_end = int(x_end)
        y_end = int(y_end)

        for x in range(x_start, x_end + 1):
            for y in range(y_start, y_end + 1):
                if instruction == "turn on":
                    grid[(x, y)] += 1
                elif instruction == "turn off":
                    grid[(x, y)] = (grid[(x, y)] - 1) if grid[(x, y)] > 0 else 0
                elif instruction == "toggle":
                    grid[(x, y)] += 2


def total_brightness(grid: dict[tuple[int, int], int]) -> int:
    brightness: int = 0
    for key, value in grid.items():
        brightness += value if value > 0 else 0
    return brightness


data = read_data("real-input.txt")
grid = create_grid(1000, 1000)
print(f"Length of grid: {len(grid)}")
lighting(grid, data)
result = total_brightness(grid)
print(f"Result: {result}")
