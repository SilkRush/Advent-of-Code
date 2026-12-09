def get_data(filename: str) -> list[int]:
    result: list[int] = []
    with open(filename, "r") as file:
        for line in file:
            result.append(int(line))
    return result


def counter(data: list[int]) -> dict[int, int]:
    result: dict[int, int] = {}
    for each in data:
        result[each] = 0
    for each in data:
        result[each] += 1
    return result


def sort_data(data: dict[int, int]) -> list[tuple[int, int]]:
    return sorted(data.items(), key=lambda item: item[1])


def most_multiply(data: list[tuple[int, int]]) -> int:
    if len(data) >= 3:
        return data[-1][0] * data[-2][0] * data[-3][0]
    raise KeyError(f"{data} has less than 3 input")


def least_multiply(data: list[tuple[int, int]]) -> int:
    if len(data) >= 3:
        return data[0][0] * data[1][0] * data[2][0]
    raise KeyError(f"{data} has less than 3 input")


data = get_data("input.txt")
print(f"Data = {data}")
data = counter(data)
print(f"Data = {data}")
data = sort_data(data)
print(f"Data = {data}")
print(f"Most Result = {most_multiply(data)}")
print(f"Least Result = {least_multiply(data)}")
