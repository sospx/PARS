def unique_preserve_order(iterable):
    seen, res = set(), []

    for i in iterable:
        if i not in seen:
            seen.add(i)
            res.append(i)

    return res