products = [
    {
        "id": "SP001",
        "name": "Chuot khong day Logitech",
        "price": 250000,
        "stock": 15,
        "safety_stock": 20,
        "total_price_stock": 3750000,
        "status_stock": "Cảnh báo (Cần nhập hàng)"
    },
    {
        "id": "SP002",
        "name": "Chuot co day Logitech",
        "price": 100000,
        "stock": 20,
        "safety_stock": 10,
        "total_price_stock": 2000000,
        "status_stock": "An toàn"
    },
    {
        "id": "SP003",
        "name": "Ban phim may tinh",
        "price": 100000,
        "stock": 50,
        "safety_stock": 10,
        "total_price_stock": 5000000,
        "status_stock": "Quá tải"
    },
    {
        "id": "SP004",
        "name": "Camera may tinh de thuong",
        "price": 50000,
        "stock": 0,
        "safety_stock": 30,
        "total_price_stock": 0,
        "status_stock": "Hết hàng"
    },
    {
        "id": "SP005",
        "name": "Sac may tinh",
        "price": 100000,
        "stock": 30,
        "safety_stock": 10,
        "total_price_stock": 3000000,
        "status_stock": "An toàn"
    }
]

def total_stock (price, stock):
    total = price * stock
    return total

def show_product(product_list):
    if not product_list:
        print("DANH SÁCH TRỐNG !!!")
    else:
        print("-"*147)
        print(f"| {'Mã SP':<5} | {'Tên sản phẩm':<30} | {'Đơn giá vốn':<15} | {'Số lượng tồn':<13} | {'Định mức tối thiểu':<18} | {'Tổng giá trị tồn':<17} | {'Trạng thái tồn kho':<28} |")
        print("-"*147)
        for product in product_list:
            print(f"| {product['id']:<5} | {product['name']:<30} | {product['price']:<15} | {product['stock']:<13} | {product['safety_stock']:<18} | {product['total_price_stock']:<17} | {product['status_stock']:<28} |")
            print("-"*147)
            
def check_duplicate_id(product_list, id):
    for product in product_list:
        if product["id"] == id:
            return True
    return False

def check_price(name_price):
    while True:
        try:
            price = int(input(f"Nhập giá {name_price}: "))
            if price < 0:
                print("Giá phải lớn hơn 0!!!")
                continue
            return price
        except ValueError:
            print("Giá phải là số!!! Hãy thử lại")

def check_stock(name_stock):
    while True:
        try:
            stock = int(input(f"Nhập số lượng tồn kho {name_stock}: "))
            if stock < 0:
                print("Số lượng tồn kho phải lớn hơn 0!!!")
                continue
            return stock
        except ValueError:
            print("Số lượng tồn kho phải là số!!! Hãy thử lại")
        
def auto_status (stock, safety_stock):
    if stock == 0:
        return "Hết hàng"
    elif stock < safety_stock:
        return "Cảnh báo"
    elif stock <= safety_stock*3:
        return "An toàn"
    else:
        return "Quá tải"
    
def add_product(product_list):
    while True:
        new_id = input("Nhập mã sản phẩm thêm mới: ").strip().upper()
        if new_id == "":
            print("ID không được để trống!")
        elif check_duplicate_id(product_list, new_id) == True:
            print("ID này đã có trong danh sách! Hãy thử ID khác")
        else:
            break
    
    while True:
        new_name = input("Nhập tên sản phẩm: ").strip()
        if new_name == "":
            print("Tên không được để trống!")
        else:
            break
    
    new_price = check_price("mới")
    new_stock = check_stock("mới")
    new_safety_stock = check_stock("(mức tối thiểu)")
    new_total_price_stock = total_stock(new_price, new_stock)
    new_status = auto_status(new_stock, new_safety_stock)

    new_product = {
        "id": new_id,
        "name": new_name,
        "price": new_price,
        "stock": new_stock,
        "safety_stock": new_safety_stock,
        "total_price_stock": new_total_price_stock,
        "status_stock": new_status
    }

    product_list.append(new_product)
    print("Đã thêm thành công!")

def update_product(product_list):
    while True:
        update_id = input("Mời bạn nhập ID cần cập nhật: ").strip().upper()
        if update_id == "":
            print("ID không để trống!")
        elif check_duplicate_id(product_list, update_id) != True:
            print("Không tìm thấy ID bạn muốn cập nhật! Hãy thử lại!")
        else:
            break
    
    update_price = check_price("cập nhật")
    update_stock = check_stock("cập nhật")
    update_safety_stock = check_stock("(mức tối thiểu)")

    for product in product_list:
        if product['id'] == update_id:
            product['price'] = update_price
            product['stock'] = update_stock
            product['safety_stock'] = update_safety_stock
            product['total_price_stock'] = total_stock(update_price, update_stock)
            product['status_stock'] = auto_status(update_stock, update_safety_stock)

    print("Cập nhật thành công!")

def remove_product(product_list):
    while True:
        remove_id = input("Mời bạn nhập ID cần xóa: ").strip().upper()
        if remove_id == "":
            print("ID không để trống!")
        elif check_duplicate_id(product_list, remove_id) != True:
            print("Không tìm thấy ID bạn muốn xóa! Hãy thử lại!")
        else:
            break
    
    confirm = input("Bạn có chắc chắn muốn xóa sản phẩm này khỏi danh mục không? (Y/N)").strip().upper()
    if confirm == "N":
        print("Đã hủy thao tác xóa!")
    else:
        for product in product_list:
            if product["id"] == remove_id:
                product_list.remove(product)
        
        print("Xóa thành công!")

def search_product(product_list):
    while True:
        search_id = input("NHập ID hoặc tên sản phẩm: ").strip()
        if search_id == "":
            print("ID tìm kiếm không được để trống!")
        else:
            break
    flag = False
    print("-"*147)
    print(f"{'| Mã SP':<5} | {'Tên sản phẩm':<30} | {'Đơn giá vốn':<15} | {'Số lượng tồn':<13} | {'Định mức tối thiểu':<18} | {'Tổng giá trị tồn':<17} | {'Trạng thái tồn kho':<28} |")
    print("-"*147)
    for product in product_list:
        if product['id'] == search_id.upper() or search_id in product['name'].lower():
            flag = True
            print(f"| {product['id']:<5} | {product['name']:<30} | {product['price']:<15} | {product['stock']:<13} | {product['safety_stock']:<18} | {product['total_price_stock']:<17} | {product['status_stock']:<28} |")
            print("-"*147)
    
    if flag == False:
        print(f"                            Hệ thống không tìm thấy ID hoặc tên sản phẩm có giá trị là {search_id}!")

def quantity_status(product_list):
    count_hh = 0
    count_cb = 0
    count_at = 0
    count_qt = 0

    for product in product_list:
        if product['status_stock'] == "Hết hàng":
            count_hh += 1
        elif product['status_stock'] == "Cảnh báo":
            count_cb += 1
        elif product['status_stock'] == "An toàn":
            count_at += 1
        else:
            count_qt += 1

    print("--- THỐNG KÊ SỐ LƯỢNG TRẠNG THÁI KHO HÀNG ---")
    print("Hết hàng: ",count_hh)
    print("Cảnh báo: ",count_cb)
    print("An toàn: ",count_at)
    print("Quá tải: ",count_qt)
        
def main():
    while True:
        print()
        print("--- KHO QUẢN LÝ DANH MỤC SẢN PHẨM VÀ HÀNG TỒN KHO ---")
        print("1. Hiển thị danh sách kho hàng")
        print("2. Khai báo sản phẩm mới")
        print("3. Cập nhật số lượng và giá vốn")
        print("4. Xóa sản phẩm khỏi danh mục")
        print("5. Tìm kiếm sản phẩm")
        print("6. Thống kê trạng thái kho hàng")
        print("7. Phân loại trạng thái tự động")
        print("8. Thoát chương trình")

        choice = input("Nhập lựa chọn của bạn: ").strip()
        print()
        if choice == "1":
            show_product(products)
        elif choice == "2":
            add_product(products)
        elif choice == "3":
            update_product(products)
        elif choice == "4":
            remove_product(products)
        elif choice == "5":
            search_product(products)
        elif choice == "6":
            quantity_status(products)
        elif choice == "7":
            print("Đang tiến hành phân loại trạng thái tự động...!")
            for product in products:
                product['status_stock'] = auto_status(product['stock'], product['safety_stock'] )

            print("Thành công !!! Hãy chọn 1 để xem lại danh sách nhé!")
        elif choice == "8":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            print("Dừng chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ! Hãy thử lại")

main()