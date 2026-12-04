import math


def is_square(n):
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n


if __name__ == "__main__":
    print(is_square(-1))   
    print(is_square(0))    
    print(is_square(3))    
    print(is_square(4))    
    print(is_square(25))   
    print(is_square(26))   