def stray(arr: list[int]) -> int:
    for num in arr:
        if arr.count(num) == 1:
            return num

            print(stray([1, 1, 2]))                            # 2
print(stray([17, 17, 3, 17, 17, 17, 17]))           # 3