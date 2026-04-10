import os

print("Building RotLang EXE...")

os.system("pip install pyinstaller")
os.system("pyinstaller --onefile cli.py --name rot")

print("\nDone! EXE is in /dist folder")