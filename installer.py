import os

def install():
    path = os.path.dirname(os.path.abspath(__file__))

    print("\n=== ROTLANG INSTALLER ===")
    print("Add this folder to your PATH manually:")
    print(path)

    print("\nThen you can run:")
    print("rot run file.rot")

if __name__ == "__main__":
    install()