m = int(input())
n = int(input())

so_gan_nhat = int(input())
khoang_cach_min = abs(so_gan_nhat - m)

for _ in range(n - 1):
    x = int(input())
    kc = abs(x - m)
    if kc < khoang_cach_min:
        khoang_cach_min = kc
        so_gan_nhat = x

print(so_gan_nhat)
print(khoang_cach_min)