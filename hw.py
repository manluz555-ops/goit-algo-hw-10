import pulp

model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat='Integer')
juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat='Integer')

model += lemonade + juice, "Total_Production"

model += 2 * lemonade + 1 * juice <= 100, "Water"
model += 1 * lemonade <= 50, "Sugar"
model += 1 * lemonade <= 30, "Lemon_Juice"
model += 2 * juice <= 40, "Fruit_Puree"

model.solve()

print("Статус:", pulp.LpStatus[model.status])
print("Лимонад:", lemonade.value())
print("Фруктовий сік:", juice.value())
print("Загальна кількість продуктів:", lemonade.value() + juice.value())
