def get_sum(a: int, b: int) -> int:
    start, end = min(a, b), max(a, b)
    count = end - start + 1
    return count * (start + end) // 2


    print(get_sum(1, 0))    
print(get_sum(1, 2))    
print(get_sum(9, 6))    
print(get_sum(1, 1))    
print(get_sum(-1, 0))   
print(get_sum(-1, 2))   