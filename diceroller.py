import random
while True:
    amount = int(input("How many dice would you like to roll? "))
    if amount > 10 or amount < 1:
        print(f"{amount} is too high or low (1-10)")
    else:
        break
    
dice = {
    1: """
+---------+
|         |
|    ●    |
|         |
+---------+
""",
    2: """
+---------+
| ●       |
|         |
|       ● |
+---------+
""",
    3: """
+---------+
| ●       |
|    ●    |
|       ● |
+---------+
""",
    4: """
+---------+
| ●     ● |
|         |
| ●     ● |
+---------+
""",
    5: """
+---------+
| ●     ● |
|    ●    |
| ●     ● |
+---------+
""",
    6: """
+---------+
| ●     ● |
| ●     ● |
| ●     ● |
+---------+
"""
}

total = 0

keys = list(dice.keys())

for i in range(amount):
    randval = random.choice(keys)
    values = dice[randval]
    print(values)
    total += randval

print(f"The total is: {total}")
