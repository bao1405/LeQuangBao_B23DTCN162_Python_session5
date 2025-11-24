import csv

input_file = "students.csv"
output_file = "high_grade_students.csv"

high_students = []

with open(input_file, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)  # Giả sử có dòng tiêu đề

    for row in reader:
        name, age, grade = row
        if float(grade) >= 7:
            high_students.append(row)

# Ghi ra file mới
with open(output_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(header)      # ghi lại tiêu đề
    writer.writerows(high_students)

print("Danh sách học sinh điểm cao đã được ghi vào high_grade_students.csv")
