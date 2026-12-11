def file_read(filename: str) -> list[str]:
    result: list[str] = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            result.append(line.strip())
    return result


def check_repeat(data: str) -> bool:
    for i, char in enumerate(data):
        if i + 1 < len(data):
            piece = data[i : i + 2]
            print(piece)
            if piece in data[i + 2 :]:
                return True
    return False


def check_overlap(data: str) -> bool:
    for i, char in enumerate(data):
        if i + 2 < len(data):
            if data[i] == data[i + 2]:
                return True
    return False


def check(data: str) -> bool:
    if not check_repeat(data):
        return False
    if not check_overlap(data):
        return False
    return True


def valid_counter(data_list: list[str]) -> int:
    count = 0
    for data in data_list:
        if check(data.strip()):
            count += 1
    return count


data = file_read("real-input.txt")
result = valid_counter(data)
print(data)
print(result)

# test = "jchzalrnumimnmhp"
# print(f"Check Invalid = {check_invalid(test)}")
# print(f"Check Vowel = {check_vowel(test)}")
# print(f"Check repeat = {check_repeat(test)}")
# print(f"Check = {check([test])}")
