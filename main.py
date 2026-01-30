def tub_sonmi(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


son = 29
if tub_sonmi(son):
    print(son, "tub son")
else:
    print(son, "tub emas")
