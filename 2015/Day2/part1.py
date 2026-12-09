def read_data(filename: str) -> list[dict[str, int]]:
    result: list[dict[str, int]] = []
    with open(filename, "r") as file:
        for line in file:
            length, width, height = line.strip().split("x")
            dimension: dict[str, int] = {}
            dimension["length"] = int(length)
            dimension["width"] = int(width)
            dimension["height"] = int(height)
            result.append(dimension)
    return result


def wrapping_area(data_list: list[dict[str, int]]) -> int:
    result = 0
    for data in data_list:
        length = data["length"]
        width = data["width"]
        height = data["height"]
        area = 2 * length * width + 2 * width * height + 2 * length * height
        least_value = min(length * width, width * height, length * height)
        result = area + least_value
    return result


data = read_data("real-input.txt")
result = wrapping_area(data)
print(data)
print(result)
