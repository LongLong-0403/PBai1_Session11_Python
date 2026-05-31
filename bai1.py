"""
1. Tuple product_info ban đầu có bao nhiêu phần tử?
-> tuple hiện tại có 4 phần tử 
2. Phần tử "SP001" đang nằm ở index nào?
-> "SP001" nằm ở index 0
3. Vì sao dòng sau lấy sai mã sản phẩm?
product_code = product_info[1]
--> Vì product_info[1] là phần tử ở vị trí index 1, tương ứng:"Áo polo nam"
4. Phần tử "Áo polo nam" đang nằm ở index nào?"Áo polo nam" nằm ở index 1
Vì sao dòng sau lấy sai tên sản phẩm?product_name = product_info[2]"Size L"
-> muốn lấy sản phẩm đúng : product_name = product_info[1]
Muốn đếm số phần tử trong tuple cần dùng hàm nào?-> sử dụng hàm len() 
8. Vì sao dòng sau không hợp lệ? Vì tuple là immutable (không thể thay đổi trực tiếp phần tử).
--> TypeError: 'tuple' object does not support item assignment
Tuple có cho phép sửa trực tiếp phần tử không? -> Không
                                            Tuple chỉ cho phép:

                                            Truy cập dữ liệu
                                            Đếm phần tử
                                            Duyệt dữ liệu

                                            Không cho phép:

                                            Gán lại giá trị
                                            Thêm trực tiếp
                                            Xóa trực tiếp
                                            Sửa trực tiếp
10. Muốn cập nhật giá bán từ 299000 → 279000 phải làm thế nào?
Phải tạo tuple mới
    product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)

"""
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]

product_name = product_info[1]

product_length = len(product_info)

product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)