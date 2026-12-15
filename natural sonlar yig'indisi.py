def series_sum(n: int) -> str:
    total = 0.0
    for i in range(n):
        total += 1 / (1 + 3 * i)
    return f"{total:.2f}"


print(series_sum(0))  
print(series_sum(1))  
print(series_sum(2))  
print(series_sum(5))  