from pathlib import Path

current_dir = Path(__file__).parent

dir_path = current_dir / "asset" 

if dir_path.is_dir():
    print("Directory contents:")
    # iterdir() is a Python method used to list all files and folders inside a directory.
    for entry in dir_path.iterdir():
        print(entry)
else:
    print("Not a directory!")