print("Test A - 120000:", tinh_tien_sau_giam("A", 120000))
print("Test B - 200000:", tinh_tien_sau_giam("B", 200000))
python kiem_tra.py
git add the_thanh_vien.py kiem_tra.py
[200~cat << 'EOF' > the_thanh_vien.py
    """Hiển thị phí thành viên và mức giảm giá.

    Hạng A: 200.000 đồng/năm, giảm 25%.
    Hạng B: 100.000 đồng/năm, giảm 10%.

    Args:
        Không có.

    Returns:
        None: Chỉ hiển thị thông tin.
    """

    """Gọi gioi_thieu_hang_the(), nhận lựa chọn A hoặc B.
    Args:
    Returns:
    gioi_thieu_hang_the()
    while hang not in ("A", "B"):
    return hang


def tinh_tien_sau_giam(hang, tong_tien):
    Args:

        int: Số tiền phải trả, làm tròn đến đồng.
    else:
    return round(tong_tien * (1 - ty_le))

    tong_tien = int(input("Tổng hóa đơn (đồng): "))
    else:
