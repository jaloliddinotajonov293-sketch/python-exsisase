def first_non_consecutive(arr):
    for i in range(1, len(arr)):
        if arr[i] != arr[i - 1] + 1:
            return arr[i]
            
    return None


# --- Tekshirish ---
print(first_non_consecutive([1, 2, 3, 4, 6, 7, 8]))  # 6 (4 + 1 != 6)
print(first_non_consecutive([1, 2, 3, 4]))           # None (hammasi ketma-ket)
print(first_non_consecutive([-3, -2, 0, 1]))       # 0 (-2 + 1 = -1 != 0)
print(first_non_consecutive([-5, -4, -3]))         # None (manfiy bo'lsa ham ketma-ket)