import json

filename = "user_data.json"

# Đọc JSON
with open(filename, "r", encoding="utf-8") as f:
    data = json.load(f)

# Tìm user có id = 3
user = next((u for u in data if u["id"] == 3), None)

if user:
    print("Người có id = 3:")
    print("Tên:", user["name"])
    print("Tuổi:", user["age"])
else:
    print("Không tìm thấy id = 3")

# Thêm người mới
new_id = int(input("Nhập id mới: "))
new_name = input("Nhập tên mới: ")
new_age = int(input("Nhập tuổi mới: "))

new_user = {
    "id": new_id,
    "name": new_name,
    "age": new_age
}

data.append(new_user)

# Ghi lại file
with open(filename, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("Đã thêm user mới vào file JSON.")
