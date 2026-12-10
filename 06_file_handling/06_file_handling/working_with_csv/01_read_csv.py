from pathlib import Path
import csv

current_dir = Path(__file__).parent
print(current_dir)

file_path = current_dir / "my_data.csv"

with open(file_path, 'r', encoding="utf-8-sig") as csv_file:
    csv_reader = csv.reader(csv_file)
    for row in csv_reader:
        print(row)
