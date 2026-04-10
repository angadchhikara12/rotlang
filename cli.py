import sys
from rotlang import run

def main():
    if len(sys.argv) < 3:
        print("Usage: rot run file.rot")
        return

    command = sys.argv[1]
    file = sys.argv[2]

    if command == "run":
        with open(file, "r", encoding="utf-8") as f:
            run(f.read())

if __name__ == "__main__":
    main()