def tinh_gia_ve(tuoi, gia_ve_goc = 80000):
    if tuoi <= 12:
        return gia_ve_goc * 0.5
    elif tuoi >= 60:
        return gia_ve_goc  * 0.7
    else:
        return gia_ve_goc
tuoi = int(input())
gia_ve_goc_khac = int(input())
gia_ve_goc = tinh_gia_ve(tuoi)
gia_ve_goc_khac = tinh_gia_ve(gia_ve_goc = gia_ve_goc_khac, tuoi = tuoi)
print(f"{gia_ve_goc:.0f}")
print(f"{gia_ve_goc_khac:.0f}")
