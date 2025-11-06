import sys
import os


PREFIX = "baby"


def printNames(path: str) -> None:
    """
    if path start with $PREFIX, print the most common name of that year
    """
    with open(path, 'r') as file:
        filename = os.path.split(path)[1]
        if not filename.startswith(PREFIX):
            return
        names = file.readline().split(",")[1:]
        print(f"{filename[4:8]}. {names[0]}, {names[1]}")


def main() -> None:
    """
    runs on all files in a given directory to find out most common baby names
    """
    if len(sys.argv) != 2:
        print("Usage: baby_names.py <dir_name>")
        return
    print("The most common names for each year are:\n")
    files = os.listdir(sys.argv[1])
    for file in files:
        printNames(os.path.join(sys.argv[1], file))


if __name__ == "__main__":
    main()
