def sum_mix(arr):
    return sum(int(x) for x in arr)


if __name__ == "__main__":
    print(sum_mix([9, 3, '7', '543']))      # 22
    print(sum_mix(['5', '13234', 9, 3, 2000, 1, '9', 6, 7]))  # 42
    print(sum_mix(['3', 6, 644, 0, '56', 8, 5, '34', 2, '0']))  # 41