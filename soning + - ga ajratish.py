def invert(lst):
    result = []
    for num in lst:
        result.append(-num)
    return result

# --- Tekshirish ---
asl_royxat = [1, 2, 3, 4, 5]
teskari_royxat = invert(asl_royxat)

print("Asl ro'yxat:    ", asl_royxat)      
print("Teskari ro'yxat:", teskari_royxat)  
print("Bo'sh ro'yxat:  ", invert([]))        