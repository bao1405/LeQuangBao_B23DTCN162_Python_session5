from datetime import datetime

filename = "log.txt"

today = datetime.today().date()

with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        # Giả sử format: "2025-11-24 08:35:00 - Message..."
        timestamp_str = line.split(" - ")[0]

        try:
            timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            print("Dòng không đúng định dạng timestamp:", line)
            continue

        if timestamp.date() == today:
            print(line)
 