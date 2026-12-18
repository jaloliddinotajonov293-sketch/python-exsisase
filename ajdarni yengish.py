def hero(bullets: int, dragons: int) -> bool:
    return bullets >= dragons * 2

    print(hero(10, 5))  # True  (10 >= 10)
print(hero(7, 4))   # False (7 < 8)
print(hero(0, 0))   # True  (0 >= 0)