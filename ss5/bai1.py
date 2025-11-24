filename = "file.txt"

# Đọc nội dung file (nếu chưa có sẽ tạo rỗng)
try:
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
        print("Nội dung file hiện tại:")
        print(content)
except FileNotFoundError:
    print("File chưa tồn tại, sẽ được tạo mới.")
    content = ""

# Nhập dòng mới
new_line = input("Nhập dòng văn bản mới: ")

# Ghi vào cuối file
with open(filename, "a", encoding="utf-8") as f:
    f.write("\n" + new_line)

print("Đã ghi vào cuối file.")
