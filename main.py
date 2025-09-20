import os
import csv
import time
import sys
from startfile import startfile

def runningProgram(directoryPath: str, csvName: str, drivePath: str, directoryList: list) -> list|str:
    entries: list = []
    files: set = set()
    new_files: list = []
    entries.append(directoryPath)
    for directory in directoryList:
            if os.path.isdir(os.path.join(directoryPath, directory)):
                entries.append(os.path.join(directoryPath, directory))

    with open(csvName, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            files.add(row['file'])

    for entry in entries:
        folder: list = os.listdir(entry)
        for file in folder:
            if file not in files:
                new_files.append({"folder": entry, "file": file})
            if os.path.isdir(os.path.join(entry, file)):
                if os.path.join(entry, file) not in entries:
                    entries.append(os.path.join(entry, file))


    
    if new_files:
        with open(csvName, 'a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=["folder", "file"])
            writer.writerows(new_files)
        open_with_default_app(drivePath)
        return new_files
    
    return "No new files."

def open_with_default_app(file_path):
    startfile(file_path)

def main():
    directoryPath: str = input("Enter path for backup folders: ")
    csvName: str = 'file_names.csv'
    drivePath: str = input("Enter drive path: ")
    try:
        directoryList: list = os.listdir(directoryPath)
    except:
        sys.exit(f'Failed to open directory')
    
    user_input = input("Run? y or n: ").lower().strip()

    if "y" in user_input:
        output = runningProgram(directoryPath, csvName, drivePath, directoryList)
        print(output)
    else:
        time.sleep(1)
        print(".", end='')
        print(".", end='')
        time.sleep(1)
        print(".", end='')
        time.sleep(1)
        print("Ok")


if __name__ == "__main__":
    main()