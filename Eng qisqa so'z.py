def find_short(s):
    words = s.split(" ")
    return min(len(word) for word in words)


print(find_short("bitcoin take over the world maybe who knows perhaps"))   # 3
print(find_short("turns out random test cases are easier than writing out basic ones"))   # 3
print(find_short("Let's travel abroad shall we"))   # 2