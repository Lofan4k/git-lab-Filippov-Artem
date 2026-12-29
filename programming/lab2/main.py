# Лабораторная работа №14. Словари. Вариант 28
# Подсчёт голосов на выборах: каждая строка входных данных имеет вид «Фамилия количество голосов».
# Нужно просуммировать голоса по каждому кандидату и вывести фамилии по порядку.

# Входные данные 
tests = [
    [
        "McCain 10",
        "McCain 5",
        "Obama 9",
        "Obama 8",
        "McCain 1",
    ],
    [
        "Ivanov 1",
    ],
]

for number, data in enumerate(tests, start=1):
    votes = {}  # ключ - фамилия кандидата, значение - сумма голосов

    for line in data:
        if not line.strip(): continue
        surname, count = line.split()
        votes[surname] = votes.get(surname, 0) + int(count)

    print(f"Пример {number}")
    print("Ввод:")
    for line in data:
        print(line)

    print("Вывод:")
    for surname in sorted(votes):
        print(surname, votes[surname])
    print()
