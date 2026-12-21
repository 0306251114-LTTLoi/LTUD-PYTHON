import math

def la_hinh_thang_can(a, b, c):
    return a > b > 0 and c > (a - b) / 2

def tinh_hinh_thang_can(a, b, c):
    chu_vi = a + b + 2 * c
    h = math.sqrt(c**2 - ((a - b) / 2)**2)
    dien_tich = (a + b) * h / 2
    return chu_vi, dien_tich