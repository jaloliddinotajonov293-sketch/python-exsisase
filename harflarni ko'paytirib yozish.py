def accum(st: str) -> str:
    return "-".join(char.upper() + char.lower() * i for i, char in enumerate(st))

    print(accum("abcd"))     
print(accum("RqaEzty"))  
print(accum("jaloliddin"))     