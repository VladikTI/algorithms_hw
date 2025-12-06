import csv

with open('first.csv', mode='r', encoding='utf-8') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        print(row)

import csv

books = [
    {'title': 'Война и мир', 'author': 'Толстой', 'year': 1869},
    {'title': '1984', 'author': 'Оруэлл', 'year': 1949},
]
positions = [
    {'Дата': "01.01.2023", "Товар": "Телефон", "Сумма": 1200 },
    {'Дата': "02.01.2023", "Товар": "Ручка", "Сумма": 100 },
    {'Дата': "03.01.2023", "Товар": "Ноутбук", "Сумма": 15000 },
]
grades = [
    {"Студент": "Анна", "Математика" : 5, "Физика" : 4, "Химия" : 5},
    {"Студент": "Борис", "Математика" : 4, "Физика" : 3, "Химия" : 4},
    {"Студент": "Виктор", "Математика" : 5, "Физика" : 5, "Химия" : 5},
]
data1 = [
    {"ID" : 1, "Имя": "Анна", "Возраст": "20"},
    {"ID" : 2, "Имя": "Борис", "Возраст": "22"},
]
data2 = [
    {"ID" : 3, "Имя": "Виктор", "Возраст": "21"},
    {"ID" : 4, "Имя": "Галина", "Возраст": "19"},
]
headers = books[0].keys() # получаем ключи по первому словарю

def CreateDictCSV(filename  , InputDict):
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        headers = InputDict[0].keys()
        writer = csv.DictWriter(file,fieldnames=headers)
        writer.writeheader() #запись заголовков
        writer.writerows(InputDict)    

def readDictCSV(filename  ):
    with open(filename, mode='r', encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            print(row)

def filterSCF(filename : str):
    with open(filename, mode='r', encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)
        for row in csv_reader:
            if int(row["Сумма"]) > 1000:
                print(row)

def averageGrade(filename : str):
    with open(filename, mode='r', encoding='utf-8') as file:
        csv_reader = csv.DictReader(file)  
        for row in csv_reader:
            count = 0
            for key in row.keys():
                if key != "Студент":
                    count += int(row[key])
            print(f"Студент {row['Студент']}, Средняя оценка: {round(count/3,2)}")

def mergeCSV(filename1 : str, filename2 : str):
    with open(filename1, mode='a', encoding='utf-8') as file1: #Объединяем в первый файл
        csv_reader1 = csv.DictReader(file1) 
    with open(filename2, mode='r', encoding='utf-8') as file2:
        csv_reader2 = csv.DictReader(file2) 
    new_rows = file2
    writer = csv.DictWriter(file1,fieldnames = new_rows.keys)
    writer.writerows(new_rows)

def mergeCSV(filename1: str, filename2: str):
    # Открываем второй файл для чтения данных
    with open(filename2, mode='r', encoding='utf-8', newline='') as file2:
        csv_reader2 = csv.DictReader(file2)
        rows_to_add = list(csv_reader2)  # считываем все строки

    # Открываем первый файл в режиме добавления для записи новых строк
    with open(filename1, mode='a', encoding='utf-8', newline='') as file1:
        csv_fieldnames = rows_to_add[0].keys() if rows_to_add else []
        writer = csv.DictWriter(file1, fieldnames=csv_fieldnames)
        writer.writerows(rows_to_add)
#Создание файлов
CreateDictCSV("new.csv",books)
CreateDictCSV("market.csv",positions)
CreateDictCSV("students.csv",grades)
CreateDictCSV("file1.csv",data1)
CreateDictCSV("file2.csv",data2)
#Работа с файлами
readDictCSV("new.csv")
readDictCSV("market.csv")
print("============  Фильтр CSV ===============")
filterSCF("market.csv")
print("============  Статистика по студентам ===============")
averageGrade("students.csv")
print("============  Объединение файлов ===============")
print("До: ")
print("Файл1: ")
readDictCSV("file1.csv")
print("Файл2: ")
readDictCSV("file2.csv")

mergeCSV("file1.csv","file2.csv")
print("После: ")
readDictCSV("file1.csv")