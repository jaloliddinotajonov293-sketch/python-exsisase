def minimum(arr):
    lowest = arr[0]
    for num in arr:
        if num < lowest:
            lowest = num
    return lowest


def maximum(arr):
    highest = arr[0]
    for num in arr:
        if num > highest:
            highest = num
    return highest



royxat = [4, 6, 2, 1, 9, 63, -134, 566]
print("Min:", minimum(royxat))  
print("Max:", maximum(royxat)) 
print("Bitta son:", minimum([5]), maximum([5]))  