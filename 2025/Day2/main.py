def even_length_checker(input: str) -> bool:
    value: int = len(input) // 2
    if value * 2 == len(input):
        return True
    return False


def digit_half(digit):
    digit = str(digit)
    return int(int(digit) // 10 ** (len(digit) / 2))


def two_half_merger(digit):
    result = str(digit) + str(digit)
    return int(result)


def checker(filename: str):
    result: list[int] = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            data: list[str] = [p.strip() for p in line.strip().split(",") if p.strip()]

            for each in data:
                lower, upper = each.strip().split("-", 1)
                low = int(lower)
                high = int(upper)
                tester = low
                while tester <= int(upper):
                    current_string = str(tester)
                    if even_length_checker(current_string):
                        half = digit_half(current_string)
                        merged = two_half_merger(half)
                        if merged < tester:
                            half += 1
                            merged = two_half_merger(half)
                        if low <= merged <= high:
                            result.append(merged)
                        tester = two_half_merger(half + 1)
                    else:
                        tester = 10 ** len(current_string)
    return sum(result)


test = "12345678"


print(f"Result of {test} = {digit_half(test)}")
print(f"Result of input = {checker('input.txt')}")
