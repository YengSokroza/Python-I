from pathlib import Path
import datetime

current_dir = Path(__file__).parent

file_path = current_dir / "new_data.txt"

# stat() is a method that gets information (metadata) about a file or directory.
stats = file_path.stat()

# Get timestamps (in seconds since the epoch)
created_time = stats.st_birthtime
modified_time = stats.st_mtime

# Convert to datetime objects for easier manipulation
created_datetime = datetime.datetime.fromtimestamp(created_time)
modified_datetime = datetime.datetime.fromtimestamp(modified_time)

print("Created:", created_datetime)
print("Last Modified:", modified_datetime)