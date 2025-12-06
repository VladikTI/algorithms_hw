import json
# Процедура для формирования файла
def makejson():
    data = {
        "name": "Artyom",
        "subname": "Biryukov",
        "age":23,
        "isStudent": "true",
        "adress": ["Moscow", "stPeterburg"],
        "Job": {"location": "moscow", "profile": "programmist"}
    }
    with open("myOutput.json", "w",encoding='utf-8') as file:
        json.dump(data,file,indent = 4)

# Процедура для чтения файла
# Возвращает строку
def readJson(filename) -> str:
    # print(filename)
    with open (filename,"r", encoding='utf-8') as file:
        result = json.load(file)
    return result

# Процедура для добавления поля в json
def expandJson(file):
    with open(filename, "r", encoding='utf-8') as file:
        result = json.load(file)
        result["email"] = "m@gmail.ru"
    with open(filename,"w",) as file:
        json.dump(result,file,indent = 4)

# Процедура для поиска книги по автору
# Вoзвращает словарь
def findBook(author : str) -> dict:
    flag = 0 
    with open("books.json","r", encoding='utf-8') as file:
        result = json.load(file)
    for i in range(len(result)):
        if result[i].get("автор") == author:
            flag = 1
            return result[i]
    if flag == 0:
        print("Нет книг с таким автором")

# Процедура для проверки на ошибки
def catcherror(filename):
    import sys
    import os.path
    flag = 0
    path = filename
    #Проверка на наличие файла
    #Изначально файлы находятся в той же дирректории, что и скрипт
    if os.path.isfile(path):
        print()
    else:
        print("Файл не найден")
        sys.exit()   
    if os.path.getsize(path) == 0:
        print("Пустой файл")
        sys.exit()   

def jsonToDict(first_list:list):
    day = 1
    new_dict = dict()
    for i in first_list:
        new_dict[day] = i
        day +=1
    return new_dict

#Процедура поиска товара по названию, реккурсивно
#Возвращает список
def findProduct(from_json, word) -> list :
    for i in from_json:
        for j in from_json[i]:
            for k in range(len(from_json[i][j])):
                # 3 вложенных цикла
                # За счет того, что циклы расположены внутри функции
                # Можно выйти досрочно из всех циклов сразу с помощью return
                if word in from_json[i][j][k] == word:
                    return [i,j,word]


""" 
=====================================================
================ Основное тело ======================
=====================================================
"""

makejson()
filename = str(input("Введите название файла. Доступны: myOutput, data: "))
filename += ".json" #корректное имя файла
catcherror(filename)
from_json=readJson(filename)
print(from_json)
expandJson(filename)
from_json=readJson(filename)
print("Обновление файла:")
print(from_json)
print()
author = str(input("Введите автора для поиска книги, доступны: Булгаков, Достоевский, Толстой: "))
founded = findBook(author)
print(founded)
print("Преобразование списка из JSON в DICT")
first_list = readJson("temperature.json")
print(f"изначальный список: {first_list}")
new_dict = jsonToDict(first_list)
print(f"Полученный словарь: {new_dict} ")
print("JSON со структурой категория → подкатегория → товары ")
from_json = readJson("catalogue.json")
print(f"Каталог: {from_json}")
word = input("введите искомый товар: ")
product = findProduct(from_json,word)
print(f"{product[0]} -> {product[1]} -> {product[2]}")