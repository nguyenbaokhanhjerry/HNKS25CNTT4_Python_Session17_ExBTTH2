# Phân tích Input / Output
# Hàm display_labels()
# Input
# Không có tham số
# Sử dụng biến toàn cục product_list
# Output
# Không trả về dữ liệu
# Hiển thị tem nhãn sản phẩm bằng format_map() và F-String
# Hàm sort_products()
# Input
# Không có tham số
# Sử dụng biến toàn cục product_list
# Output
# Không trả về dữ liệu
# Sắp xếp sản phẩm theo Rating giảm dần
# Nếu Rating bằng nhau thì sắp xếp theo Giá tăng dần
# Hàm calculate_total_inventory_value()
# Input
# Không có tham số
# Sử dụng biến toàn cục product_list
# Output
# Trả về tổng giá trị kho hàng (int)
# Sử dụng functools.reduce() để cộng dồn giá tiền
# Hàm product_sort_key(product)
# Input
# product: Chuỗi sản phẩm dạng
# "MãSP-Tên-Giá-ĐánhGiá"
# Output
# Trả về tuple (-rating, price)
# Phục vụ cho việc sắp xếp đa tiêu chí
# Hàm main()
# Input
# Không có tham số
# Output
# Không trả về dữ liệu
# Hiển thị menu và điều hướng chương trình
# Phân tích cơ chế key trong hàm sort()
# sort(key=...) sẽ không sắp xếp trực tiếp dữ liệu gốc.
# Nó gọi hàm key cho từng phần tử và lấy giá trị trả về
# làm tiêu chí so sánh.
# Ví dụ:
# product_list.sort(key=product_sort_key)
# Với sản phẩm:
# P01-Tai Nghe Bluetooth-550000-4.5
# Hàm key trả về:
# (-4.5, 550000)
# Với sản phẩm:
# P03-Bàn Phím Cơ-850000-4.5
# Hàm key trả về:
# (-4.5, 850000)
# Python sẽ so sánh tuple từ trái sang phải.
# So sánh:
# (-4.5, 550000)
# (-4.5, 850000)
# Thành phần đầu tiên bằng nhau (-4.5)
# Python tiếp tục so sánh thành phần thứ hai.
# 550000 < 850000
# nên P01 đứng trước P03.
# Dấu âm trước rating (-rating)
# giúp Rating được sắp xếp giảm dần.
# Giá tiền giữ nguyên (price)
# nên được sắp xếp tăng dần.
# Vì vậy tuple (-rating, price)
# giải quyết được yêu cầu sắp xếp đa tiêu chí:
# Rating giảm dần
# Giá tăng dần
# Phân tích cơ chế accumulator của reduce()
# reduce() cộng dồn dữ liệu trong danh sách
# thông qua một biến tích lũy gọi là accumulator.
# Ví dụ:
# prices = [550000, 250000, 850000]
# reduce(lambda acc, x: acc + x, prices)
# Bước 1:
# acc = 550000
# x = 250000
# Kết quả = 800000
# Bước 2:
# acc = 800000
# x = 850000
# Kết quả = 1650000
# reduce trả về:
# 1650000
# Accumulator chính là biến lưu kết quả tạm thời
# sau mỗi lần cộng dồn.



import functools
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]
def display_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {code} | Tên: {name} | Giá: {price} VND | Rating: {rating}*"
    for product in product_list:
        data = product.split("-")
        if len(data) != 4:
            print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
            continue
        code, name, price, rating = data
        info = {
            "code": f"{code:<10}",
            "name": f"{name:<20}",
            "price": f"{int(price):,}",
            "rating": rating
        }
        print(template.format_map(info))
def product_sort_key(product):
    data = product.split("-")
    if len(data) != 4:
        return (999999, 999999)
    price = data[2]
    rating = data[3]
    if not price.isdigit():
        return (999999, 999999)
    return (-float(rating), int(price))
def sort_products():
    product_list.sort(key=product_sort_key)
    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i in range(len(product_list)):
        print(f"{i + 1}. {product_list[i]}")
def calculate_total_inventory_value():
    prices = []
    for product in product_list:
        data = product.split("-")
        if len(data) != 4:
            print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
            continue
        price = data[2]
        if price.isdigit():
            prices.append(int(price))
    if len(prices) == 0:
        return 0
    total = functools.reduce(lambda acc, x: acc + x, prices)
    return total
def main():
    while True:
        print("============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                display_labels()
            case "2":
                sort_products()
            case "3":
                print("--- TỔNG GIÁ TRỊ KHO ---")
                total = calculate_total_inventory_value()
                print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")
            case "4":
                print("Đóng hệ thống thành công!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-4!")
main()