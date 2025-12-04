def safe_get(d, path, default=None):
    """
    :param d:
        Словарь с вложенностью содержимого n.
    :param path:
        Список с ключами словаря.
    :param default:
        Дефолтное значение. Возвращается в случае ошибки.

    :return:
        n-мерности вложенное значение словаря.
    """

    len_path = len(path)
    next_value = []
    for key_index in range(len_path):
        try:
            if key_index == 0:
                next_value = d[path[key_index]]
            else:
                next_value = next_value[path[key_index]]
        except (KeyError, TypeError):
            return default
    return next_value


data = {
    "useтr": {
        "profile": {
            "name": "Алексей",
            "address": {
                "cit": "Москва"
            }
        }
    }
}

# Пример запуска
sp = ["user"]
print(safe_get(data, sp))
