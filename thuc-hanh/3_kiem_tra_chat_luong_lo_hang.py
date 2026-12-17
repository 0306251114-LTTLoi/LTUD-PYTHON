def phan_tich_lo_hang(tong_so_sp, so_sp_loi):
    so_sp_dat = tong_so_sp - so_sp_loi
    #lấy số lỗi chia cho số sp rồi nhân với 100 để lấy số %
    ty_le_loi = so_sp_loi / tong_so_sp * 100
    sp_dat_yc = ty_le_loi <= 5
    return so_sp_dat, ty_le_loi, sp_dat_yc
tong_so_sp = int(input())
so_sp_loi = int(input())
so_sp_dat, ty_le_loi, sp_dat_yc = phan_tich_lo_hang(tong_so_sp, so_sp_loi)
print(so_sp_dat)
print(f"{ty_le_loi:.2f}%")
if sp_dat_yc:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")
