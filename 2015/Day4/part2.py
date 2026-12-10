import hashlib


def file_read(filename: str) -> str:
    result = ""
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            result += line
    return result


def hash_md5(data: str) -> str:
    return hashlib.md5(data.encode()).hexdigest()


def check_zero(data: str) -> str:
    data = data.strip()
    check = 0
    while True:
        hash = hash_md5(data + str(check))
        if hash[:6] == "000000":
            break
        check += 1
    return check


data = file_read("real-input.txt")
hash = hash_md5(data)
result = check_zero(data)
print(data)
print(hash)
print(result)
