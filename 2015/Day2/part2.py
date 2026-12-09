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
        sorted_dimension: list[int] = sorted((length, width, height))
        wrapper = 2 * (sorted_dimension[0] + sorted_dimension[1])
        bow_length = length * width * height
        result += wrapper + bow_length
    return result


data = read_data("real-input.txt")
result = wrapping_area(data)
print(data)
print(result)
