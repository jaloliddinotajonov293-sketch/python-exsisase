def check_for_factor(base, factor):
    if base % factor == 0:
        return True
    else:
        return False


# --- Tekshirish ---
print(check_for_factor(10, 2))   # True  (10 % 2 == 0)
print(check_for_factor(63, 7))   # True  (63 % 7 == 0)
print(check_for_factor(2450, 5)) # True  (2450 % 5 == 0)
print(check_for_factor(24612, 3))# True  (24612 % 3 == 0)
print(check_for_factor(9, 2))    # False (9 % 2 == 1)
print(check_for_factor(653, 7))  # False (653 % 7 == 2)