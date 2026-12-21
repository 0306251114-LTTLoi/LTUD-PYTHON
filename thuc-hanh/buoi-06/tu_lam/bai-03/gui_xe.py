def tinh_phi(so_gio):
    """Tính tiền gửi xe: 0 giờ miễn phí, giờ đầu 5000, mỗi giờ tiếp theo 2000."""
    if so_gio == 0:
        return 0
    else:
        return 5000 + (so_gio - 1) * 2000