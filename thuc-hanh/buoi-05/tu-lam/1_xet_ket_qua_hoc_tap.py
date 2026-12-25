def tinh_diem_trung_binh(diem1, diem2, diem3):
    return (diem1 + diem2 + diem3) / 3
def du_dieu_kien(diem1, diem2, diem3):
    diem_tb = tinh_diem_trung_binh(diem1, diem2, diem3)
    if diem_tb >= 5 and diem1 >= 3 and diem2 >= 3 and diem3 >=3:
        return True
    else: 
        return False
diem1 = float(input())
diem2 = float(input())
diem3 = float(input())
diem_tb = tinh_diem_trung_binh(diem1, diem2, diem3)
print(f"{diem_tb:.2f}")
if du_dieu_kien(diem1, diem2, diem3):
    print("Đạt")
else:
    print("Chưa đạt")

