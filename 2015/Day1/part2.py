def file_read(filename: str) -> list[str]:
    result: str = ""
    with open(filename, "r", encoding="utf-8") as file:
        for each in file:
            result += each
    return result


def count_instruction(instruction: str) -> tuple[dict[str, int], str]:
    position: str = ""
    result: dict[str.int] = {}
    for i, each in enumerate(instruction):
        result[each] = result.get(each, 0) + 1
        if result.get("(", 0) - result.get(")", 0) < 0:
            position += str(i + 1) + " "
    return result, position


data = file_read("real-input.txt")
count_list, result = count_instruction(data)
print(data)
print(count_list)
print(f"Result: {result}")
