money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен
months_count=0
current_money = money_capital + salary
while current_money >= spend:
    months_count += 1
    current_money -= spend
    current_money += salary
    spend *= (1 + increase)
# TODO Посчитайте количество  месяцев, которое можно протянуть без долгов

print("Количество месяцев, которое можно протянуть без долгов:",months_count)
