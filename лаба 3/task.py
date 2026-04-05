# TODO Напишите функцию find_common_participants
def find_common_participants(x, y, d=','):
    a = x.split(d)  # создаем список из 1 команды
    b = y.split(d)  # создаем список из 2 команды
    c = [v for v in a if v in b]  # проверяем нахождение одинаковых участников
    c.sort()  # сортируем по алфавиту
    return c
t1 = "Иванов|Петров|Сидоров"
t2 = "Петров|Сидоров|Смирнов"
print(find_common_participants(t1, t2, '|'))
# TODO Провеьте работу функции с разделителем отличным от запятой
