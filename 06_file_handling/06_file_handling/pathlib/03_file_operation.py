from pathlib import Path

current_dir = Path(__file__).parent

new_file = current_dir / "new_data.txt"

new_file.touch()  # Create a file

# Write some text
# with new_file.open("w") as f:
#     f.write("Hello, pathlib!")

# Rename the file
# new_file.rename(current_dir / "renamed_data.txt")

# Delete the file
# renamed_file = Path(current_dir / "renamed_data.txt")
# renamed_file.unlink()