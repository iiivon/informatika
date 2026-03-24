salary = 5000 # ежемесячная зарплата
spend = 6000 # траты в первый месяц
months = 10 # сколько месяцев нужно продержаться
increase = 0.03 # рост трат на 3% каждый месяц

money_capital = 0 # здесь будем считать нужную подушку
current_spend = spend

for i in range(months):
    money_capital += current_spend - salary # сколько не хватает в этом месяце
    current_spend = current_spend * (1 + increase) # траты на следующий месяц

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", round(money_capital))

