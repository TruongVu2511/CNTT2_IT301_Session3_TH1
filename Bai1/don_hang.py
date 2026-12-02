
"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục GHTK."""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Trả về bản sao danh sách đơn mẫu."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Định dạng tiền."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Định dạng thông tin một đơn hàng."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


# Chức năng 1: Tính số đơn và tổng tiền thu hộ
def total_cod(orders):
    tong_tien = 0
    for order in orders:
        tong_tien += order[3]
    return len(orders), tong_tien


# Chức năng 3: Tìm kiếm đơn theo mã
def find_order(orders, code):
    code = code.strip().upper()
    so_lan_so_sanh = 0
    for order in orders:
        so_lan_so_sanh += 1
        if order[0] == code:
            return order, so_lan_so_sanh
    return None, so_lan_so_sanh


# Chức năng 2: Thêm đơn mới
def add_order(orders, code, name, district, cod_text):
    code = code.strip().upper()
    name = name.strip()
    district = district.strip()
    cod_text = cod_text.strip()

    # Kiểm tra mã đơn
    if code == "":
        raise ValueError("Mã đơn không được để trống")

    # Kiểm tra mã đơn trùng
    for order in orders:
        if order[0] == code:
            raise ValueError(f"Mã đơn {code} đã tồn tại")

    # Kiểm tra người nhận
    if name == "":
        raise ValueError("Người nhận không được để trống")

    # Kiểm tra quận
    if district == "":
        raise ValueError("Quận không được để trống")

    # Kiểm tra tiền thu hộ
    if not cod_text.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    # Chuyển tiền sang số nguyên
    cod = int(cod_text)

    new_order = [code, name, district, cod]
    orders.append(new_order)
    return new_order


# Chức năng 4: Đếm đơn theo quận
def count_by_district(orders, district):
    district = district.strip().lower()
    dem = 0
    for order in orders:
        if order[2].strip().lower() == district:
            dem += 1
    return dem
