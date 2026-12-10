from pathlib import Path

current_dir = Path(__file__).parent
#  __file__ is a special built-in variable that stores the path of the current Python script.
print(current_dir)

file_path = current_dir / "asset" / "chiikawa.jpg"

if file_path.exists():
    print("File name:", file_path.name)
    print("Parent folder:", file_path.parent)
    print("File size (bytes):", file_path.stat().st_size)
    print("Is it a file?", file_path.is_file())
else:
    print("File not found!")