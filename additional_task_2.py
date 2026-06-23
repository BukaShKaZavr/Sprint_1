def digit_root(num):
    while num > 10:
        root = 0
        for i in str(num):
            root = root + int(i)
        num = root
    return num

print(digit_root(889987))

