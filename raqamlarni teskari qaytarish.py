def digitize(n):
    return [int(d) for d in str(n)[::-1]]

# Tekshirib ko'ramiz:
print(digitize(35231))   # [1, 3, 2, 5, 3]
print(digitize(0))       # [0]
print(digitize(9876903482039548354))  # [4, 5, 6, 7, 8, 9]




