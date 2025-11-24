import os

filename = input("Nhập tên file: ")

if os.path.exists(filename):
    print("File đã tồn tại.")
else:
    print("File không tồn tại.")
