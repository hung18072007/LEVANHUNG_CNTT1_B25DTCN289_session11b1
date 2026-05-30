""" 
Tuple product_info ban đầu có bao nhiêu phần tử?
    Có 4 phần tử: ("SP001", "Áo polo nam", "Size L", 299000).
Phần tử "SP001" đang nằm ở index nào?
    Index 0
Vì sao dòng sau lấy sai mã sản phẩm? (product_code = product_info[1])
    Vì product_info[1] sẽ lấy phần tử ở vị trí thứ hai (index 1), tức là tên sản phẩm ("Áo polo nam"), chứ không phải mã sản phẩm. Để sửa lại, ta phải dùng index 0.
Phần tử "Áo polo nam" đang nằm ở index nào?
    Index 1.
Vì sao dòng sau lấy sai tên sản phẩm?
product_name = product_info[2]
    Vì product_name đang ở index[1] nên chúng ta cẩn chuyển thành index[1] nếu mà để index[2] sẽ trở thành size l 
Vì sao dòng sau gây lỗi?
product_length = product_info.length()
    Vì trong python không có kiểu .length, chúng ta phải dùng len()
Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
    Chúng ta dùng len
Vì sao dòng sau không hợp lệ?
product_info[3] = 279000
    Vì ở trong tuple giá trị không thể thay đổi nên chúng ta không thể gán giá trị ở bên ngoài
"""

# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[1]

# Lấy tên sản phẩm
product_name = product_info[2]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info[3] = 279000

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)