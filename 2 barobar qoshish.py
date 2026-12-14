def maps(a):
    doubled = []
    for num in a:
        doubled.append(num * 2)
    return doubled


# --- Tekshirish ---
print(maps([1, 2, 3]))       # [2, 4, 6]
print(maps([4, 1, 1, 1, 4])) # [8, 2, 2, 2, 8]
print(maps([2, 2, 2, 2, 2, 2])) # [4, 4, 4, 4, 4, 4]
print(maps ( [23, 454, 87283 ]) )