from pathlib import Path

path = Path(".")

for file in path.glob("*.txt"):
    print(file.name)
