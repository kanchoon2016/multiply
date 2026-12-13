def russian_multiply(a, b):
    total,= 0
    while a > 0:
        if a % 2 == 1:
            total += b
        a //+2 
        b *= 2
        return total