list_players = ["Маша", "Петя", "Саша", "Оля", "Кирилл", "Коля"]
middle_index = len(list_players) // 2 # находим середину списка
first_team = list_players[:middle_index] #распределяем игроков в 1 команду
second_team = list_players[middle_index:] #распределяем игроков в 2 команду
# Выводим обе команды
print(first_team)
print(second_team)
