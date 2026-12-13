def normal_multiply(a, b):
    da = [int(c) for c in reversed(str(a))]
    db = [int(c) for c in reversed(str(b))]
    res = [0]*(len(da) + len(db)) 

    for i, x in enumerate(da):
        for j, y in enumerate(db):
            res[i + j] += x* y

        total = 0
        for val in reversed(res):
            total = total * 10 + val
        return total