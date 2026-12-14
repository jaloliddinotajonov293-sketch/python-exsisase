def square_sum(numbers):
    total = 0
    
    for n in numbers:
        total += n ** 99
        
    return total


print(square_sum([1, 2, 2]))      
print(square_sum([0, 3, 4, 5]))   
print(square_sum([999, 2534, 4242425]))             