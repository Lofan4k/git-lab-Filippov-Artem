def median(data, interpolate=True):
    """Медиана выборки. Если interpolate=True и длина чётная, берём среднее двух средних, иначе нижний из них"""
    s = sorted(data)
    n = len(s)
    if n == 0:
        return None
    if n % 2 == 1:
        return s[n // 2]
    if interpolate:
        return (s[n // 2 - 1] + s[n // 2]) / 2
    else:
        return s[n // 2 - 1]

def vectors_to_matrix(*vectors, **kwargs):
    """Принимает векторы и normalize (по умолчанию True), возвращает матрицу"""
    normalize = kwargs.get("normalize", True)
    matrix = []
    for v in vectors:
        if normalize:
            s = 0
            for x in v:
                s = s + x * x
            norm = s ** 0.5
            row = []
            for x in v:
                if norm != 0:
                    row.append(x / norm)
                else:
                    row.append(0)
            matrix.append(row)
        else:
            matrix.append(list(v))
    return matrix


def make_dict(people):
    """Из списка словарей {'name': ..., 'age': ...} делает словарь имя: возраст"""
    res = {}
    for p in people:
        res[p['name']] = p["age"]
    return res

def main():
    """Проверка всех функций"""
    print("Задание 1")
    print(median([7, 1, 3, 5, 9]))
    print(median([4, 1, 3, 2]))
    print(median([4, 1, 3, 2], interpolate=False))
    print("Задание 2")
    print(vectors_to_matrix([3, 4], [1, 2, 2], [0, 0]))
    print(vectors_to_matrix([3, 4], [1, 2, 2], normalize=False))
    print("Задание 3")
    people = [{'name': 'Anna', 'age': 20}, {'name': 'Ivan', 'age': 25}, {"name": "Olga", "age": 31}]
    print(make_dict(people))

if __name__ == "__main__":
    main()
