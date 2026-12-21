import math
def la_so_chinh_phuong(n):
    if n < 0:
        return False
    can_bac_hai = math.isqrt(n)
    return can_bac_hai * can_bac_hai == n

def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    
    if n in (2, 3, 5, 7):
        return True
    
    if n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0:
        return False
    
    return True

if __name__ == "__main__":
    print("Kiểm tra số chính phương:")
    for x in [25, 26, 0, -4]:
        print(f"n = {x}: {la_so_chinh_phuong(x)}")

    print("Kiểm tra số nguyên tố:")
    for x in [2, 7, 49, 97, 1, 100, 101]:
        print(f"n = {x}: {la_so_nguyen_to(x)}")
        import math

def la_so_chinh_phuong(n):
    if n < 0:
        return False
    can_bac_hai = math.isqrt(n)
    return can_bac_hai * can_bac_hai == n

def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    if n in (2, 3, 5, 7):
        return True
    if n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0:
        return False
    return True

n = int(input())
print(la_so_chinh_phuong(n))
print(la_so_nguyen_to(n))