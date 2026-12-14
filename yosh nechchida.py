def get_age(age):
    return int(age[0])


# --- Tekshirish ---
print(get_age("1 year old"))   # 1
print(get_age("5 years old"))  # 5
print(get_age("0 years old"))  # 0
print(type(get_age("5 years old")))  # <class 'int'> (butun son ekanini tekshirish)