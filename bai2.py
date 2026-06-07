import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000",
    "P05-Loa Kẹo Kéo-120000VND-4.2"
]

def display_product_labels(products: list) -> None:
    print("\n--- DANH SÁCH TEM NHÃN ---")
    
    for item in products:
        parts = item.split('-')
        
        if len(parts) < 4:
            product_id = parts[0] if len(parts) > 0 else "N/A"
            print(f"Bỏ qua sản phẩm {product_id} do sai cấu trúc dữ liệu")
            continue
            
        try:
            price = int(parts[2])
            rating = float(parts[3])
            
            product_info = {
                'id': parts[0],
                'name': parts[1]
            }
            
            template = "Mã: {id:<10} | Tên: {name:^22}"
            base_label = template.format_map(product_info)
            
            print(f"{base_label} | Giá: {price:>11,} VND | Rating: {rating}*")
            
        except ValueError:
            print(f"Bỏ qua sản phẩm {parts[0]} do lỗi định dạng giá/đánh giá.")

def sort_smartly(products: list) -> list:
    def extract_sort_key(item: str) -> tuple:
        parts = item.split('-')
        if len(parts) < 4 or not parts[2].isdigit():
            return (float('inf'), float('inf'))
            
        try:
            price = int(parts[2])
            rating = float(parts[3])
            return (-rating, price)
        except ValueError:
            return (float('inf'), float('inf'))

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    products.sort(key=extract_sort_key)
    
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, prod in enumerate(products, 1):
        print(f"{i}. {prod}")
        
    return products

def calculate_inventory_value(products: list) -> int:
    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    
    prices_list = [
        int(item.split('-')[2]) 
        for item in products 
        if len(item.split('-')) >= 3 and item.split('-')[2].isdigit()
    ]
    
    if not prices_list:
        print("Không có dữ liệu giá trị hợp lệ để tính toán.")
        return 0

    total_value = functools.reduce(lambda acc, current_price: acc + current_price, prices_list)
    
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    
    return total_value

def main() -> None:
    global product_list
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            display_product_labels(product_list)
        elif choice == '2':
            product_list = sort_smartly(product_list)
        elif choice == '3':
            calculate_inventory_value(product_list)
        elif choice == '4':
            print("\nĐóng hệ thống. Cảm ơn bạn đã sử dụng E-Commerce Analytics!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 4.")

if __name__ == "__main__":
    main()