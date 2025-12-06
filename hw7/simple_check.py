import os
import pandas as pd

# Проверяем, существуют ли файлы
male_file = 'DZ7\\Number_of_names_man.csv'
female_file = 'DZ7\\Number_of_names_woman.csv'

print(f"Male file exists: {os.path.exists(male_file)}")
print(f"Female file exists: {os.path.exists(female_file)}")

if os.path.exists(male_file):
    print(f"Male file size: {os.path.getsize(male_file)} bytes")
    
if os.path.exists(female_file):
    print(f"Female file size: {os.path.getsize(female_file)} bytes")

# Попробуем прочитать первые несколько строк
try:
    with open(male_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()[:5]
        print(f"Male file first 5 lines:")
        for i, line in enumerate(lines):
            print(f"{i+1}: {line.strip()}")
except Exception as e:
    print(f"Error reading male file: {e}")

try:
    with open(female_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()[:5]
        print(f"Female file first 5 lines:")
        for i, line in enumerate(lines):
            print(f"{i+1}: {line.strip()}")
except Exception as e:
    print(f"Error reading female file: {e}")