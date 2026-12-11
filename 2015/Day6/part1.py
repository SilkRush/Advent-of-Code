def read_data(filename: str) -> list[tuple[str, str, str]]:
    result: list[tuple[str, str, str]] = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            instruction, start, connector, end = line.strip().rsplit(maxsplit=3)
            result.append((instruction, start, end))
    return result


def create_grid(rows: int, cols: int) -> dict[tuple[int, int], bool]:
    grid: dict[tuple[int, int], bool] = {
        (x, y): False for x in range(rows) for y in range(cols)
    }
    return grid


def lighting(grid: dict[tuple[int, int], bool], data: list[tuple[str, str, str]]):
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
                    grid[(x, y)] = True
                elif instruction == "turn off":
                    grid[(x, y)] = False
                elif instruction == "toggle":
                    grid[(x, y)] = False if grid[(x, y)] else True


def light_counter(grid: dict[tuple[int, int], bool]) -> int:
    counter: int = 0
    for key, value in grid.items():
        if value is True:
            counter += 1
    return counter


data = read_data("real-input.txt")
grid = create_grid(1000, 1000)
print(f"Length of grid: {len(grid)}")
lighting(grid, data)
result = light_counter(grid)
print(f"Result: {result}")
