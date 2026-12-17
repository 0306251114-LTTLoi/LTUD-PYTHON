x = 10;
def lay_so():
    x = 7;
    return x
print(lay_so())
print(x)

luot = 0
def tang_luot():
    global luot
    luot += 1
    return luot
print(tang_luot())
print(tang_luot())
print(luot)

def tong_hieu(a, b):
    return a + b, a - b
a = int(input())
b = int(input())
tong, hieu = tong_hieu(a, b)
print(tong)
print(hieu)

