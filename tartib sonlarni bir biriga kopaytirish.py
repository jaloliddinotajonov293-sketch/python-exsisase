def grow(arr):
    result = 1
    for x in arr:
        result *= x
    return result


if __name__ == "__main__":
    print(grow([1, 2, 3, 4]))    
    print(grow([5]))             
    print(grow([2, 2, 2, 2]))    
    print(grow([3, 0, 7]))       