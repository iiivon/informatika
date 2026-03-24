money_capital = 20000 # Подушка безопасности
salary = 5000 # Ежемесячная зарплата
spend = 6000 # Траты за первый месяц
increase = 0.05 # Ежемесячный рост цен

months = 0 # счетчик месяцев
current_spend = spend # текущие траты

while money_capital + salary >= current_spend:
    money_capital = money_capital + salary - current_spend # остаток денег
    months += 1 # добавили месяц
    current_spend = current_spend * (1 + increase) # новые траты

print("Количество месяцев, которое можно протянуть без долгов:", months)

