def divisors(n: int) -> int:
    count = 0
    i = 1
    while i * i <= n:
        if n % i == 0:
            if i * i == n:
                count += 1
            else:
                count += 2
        i += 1
    return count

    print(divisors(4))   
print(divisors(5))   
print(divisors(12))  
print(divisors(3000))  