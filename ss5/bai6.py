import json

filename = "inventory.json"

# Đọc dữ liệu JSON
with open(filename, "r", encoding="utf-8") as f:
    data = json.load(f)

# Nhập sản phẩm mới
new_product = {
    "product_id": int(input("Nhập ID sản phẩm: ")),
    "name": input("Nhập tên sản phẩm: "),
    "quantity": int(input("Nhập số lượng: ")),
    "price": float(input("Nhập giá: "))
}

# Thêm vào danh sách
data.append(new_product)

# Ghi lại file
with open(filename, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

print("Đã thêm sản phẩm mới vào inventory.json.")
