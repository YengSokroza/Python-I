import csv
from pathlib import Path

current_dir = Path(__file__).parent

file_path = current_dir / "my_data.csv"

data = [
    ['Alice', 25, 'New York'],
    ['Anna', 30, 'Los Angeles']
]

with open(file_path, 'w', newline='') as csv_file:
    csv_writer = csv.writer(csv_file)

    # Write column header
    csv_writer.writerow(['Name', 'Age', 'City'])

    # Write data row by row
    for row in data:
        csv_writer.writerow(row)