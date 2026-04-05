import csv #Импорт модуля csv
import json #Импорт модуля json

INPUT_FILENAME = "input.csv" #имя входного CSV-файла
OUTPUT_FILENAME = "output.json" #имя выходного JSON-файла

def convert() -> None:  # задаём функцию convert
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csv_file:  # открываем CSV-файл на чтение
        reader = csv.DictReader(csv_file)  # создаём объект DictReader
        data = list(reader) #преобразуем reader в список словарей

    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as json_file:#открываем JSON-файл на запись в режиме текста
        json.dump(data, json_file, indent=4, ensure_ascii=False) #сериализуем список data в JSON и записываем в файл

if __name__ == '__main__': #проверяем, что скрипт выполняется как основная программа
    convert() #вызываем функцию convert

    with open(OUTPUT_FILENAME) as output_f: #открываем полученный JSON-файл на чтение
        for i in output_f: #перебираем строки
            print(i, end="") #выводим строку
