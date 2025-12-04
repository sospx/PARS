def flatten(nested):
    res = []
    for i in nested:
        if isinstance(i, (list, tuple)):
            res.extend(flatten(i))
        else:
            res.append(i)

    return res
