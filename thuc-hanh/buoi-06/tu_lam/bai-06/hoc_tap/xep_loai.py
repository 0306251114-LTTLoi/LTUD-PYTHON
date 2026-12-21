def xep_loai(diem):
    """Xếp loại học lực theo thang điểm quy ước."""
    if diem >= 8:
        return "Giỏi"
    elif diem >= 6.5:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Chưa đạt"