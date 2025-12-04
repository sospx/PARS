def unique_by(iterable, fkey):
    new_list = list(map(fkey, iterable))
    result = []
    for el in new_list:
        if el not in result:
            result.append(el)
    return result


# Пример запуска
print(unique_by(['A', 'a', 'B', 'B', 'C'], lambda x: x.lower()))
