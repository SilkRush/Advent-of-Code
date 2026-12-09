def file_read(filename: str) -> list[str]:
    result: str = ""
    with open(filename, "r", encoding="utf-8") as file:
        for each in file:
            result += each
    return result


def count_instruction(instruction: str) -> dict[str, int]:
    result: dict[str.int] = {}
    for each in instruction:
        result[each] = result.get(each, 0) + 1
    return result


def count_floor(instruction: dict[str, int]) -> int:
    return instruction["("] - instruction[")"]


data = file_read("real-input.txt")
count_list = count_instruction(data)
result = count_floor(count_list)
print(data)
print(count_list)
print(f"Result: {result}")
