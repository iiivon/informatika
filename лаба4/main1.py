import json

file = 'input.json' #имя файла

def calc(path): #функция принимает путь к файлу
    with open('input.json', 'r') as f: #открываем файл для чтения
        data = json.load(f) #загружаем данные из json
    total = sum((i['score'] * i['weight']) for i in data) #сумма произведений
    return round(total, 3) #округляем до 3 знаков

result = calc(file) #вызываем функцию
print(result) #выводим результат