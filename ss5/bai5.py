filename = "sample.txt"

try:
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
        words = content.split()
        print("Số từ trong file:", len(words))
except FileNotFoundError:
    print("File không tồn tại.")
