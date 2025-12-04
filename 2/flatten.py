def flatten(nested):
    stak,  res = [nested], []
    while stak:
        current = stak.pop()
        if isinstance(current, (list, tuple)):
            for i in reversed(current):
                stak.append(i)
        else:
            res.append(current)
    return res