def file_read(filename: str) -> list[str]:
    result: list[str] = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            result.append(line.strip())
    return result


def check_vowel(data: str) -> int:
    char_count = {}
    for char in data:
        char_count[char] = char_count.get(char, 0) + 1
    vowel_list = "aeiou"
    return sum(char_count.get(vowel, 0) for vowel in vowel_list)


def check_repeat(data: str) -> bool:
    for i, char in enumerate(data):
        if i + 1 < len(data):
            if data[i] == data[i + 1]:
                return True
    return False


def check_invalid(data: str) -> bool:
    invalid = ["ab", "cd", "pq", "xy"]
    for each in invalid:
        if each in data:
            return True
    return False


def check(data: str) -> bool:
    if check_vowel(data) < 3:
        return False
    if not check_repeat(data):
        return False
    if check_invalid(data):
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
