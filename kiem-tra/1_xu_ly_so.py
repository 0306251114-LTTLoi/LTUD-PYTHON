try:
    n = int(input("nhap so nguyen duong 3 chu so:"))
    if n < 100 or n > 999:
        print("Du lieu khong hop le")
    else:
        hang_tram = n // 100
        hang_chuc = (n // 10) % 10
        hang_don_vi  = n % 10
    so_dao_nguoc = hang_don_vi * 100 + hang_chuc * 10 + hang_tram
    tong_chu_so = hang_tram + hang_chuc + hang_don_vi
    la_so_doi_xung = (n == so_dao_nguoc)
    la_so_armstrong = (n == hang_tram**3 + hang_chuc **3 + hang_don_vi ** 3)
    print(so_dao_nguoc)
    print(tong_chu_so)
    print(la_so_doi_xung)
    print(la_so_armstrong)
except ValueError:
    print("Du lieu khong hop le")