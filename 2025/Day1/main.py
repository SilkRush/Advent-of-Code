def parser(instruction: str) -> int:
    if instruction[0] == "L":
        instruction = instruction.replace("L", "-")
        return int(instruction)
    elif instruction[0] == "R":
        instruction = instruction.replace("R", "+")
        return int(instruction)
    raise ValueError("Invalid Input")


def counter(filename: str, start: int) -> dict[int, int]:
    result: dict[int, int] = {x: 0 for x in range(100)}
    with open(filename, "r") as file:
        for line in file:
            start = (parser(line) + start) % 100
            if start < 0:
                start += 100
            result[start] += 1
    return result


def zero_wrapper_counter(filename: str, start: int) -> tuple[dict[int, int], int]:
    result: dict[int, int] = {x: 0 for x in range(100)}
    count = 0
    with open(filename, "r") as file:
        for line in file:
            prev = start
            delta = parser(line.strip())
            start = delta + start
            if delta > 0:
                while start > 99:
                    start -= 100
                    count += 1
            elif delta < 0:
                if prev == 0:
                    count -= 1
                while start < 0:
                    start += 100
                    count += 1
                if start == 0:
                    count += 1
            result[start] += 1
    return result, count


def zero_counter(data: dict[int, int]) -> int:
    return data[0]


data = counter("input.txt", 50)
print(f"Result = {zero_wrapper_counter("input.txt", 50)}")
