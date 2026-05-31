product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

def find_product(product_id):
    for index in range(len(product_list)):
        if product_list[index]["product_id"] == product_id:
            return index
    return -1

def display_products():
    if len(product_list) == 0:
        print("Danh sách sản phẩm hiện đang trống.")
    else:
        print("\nDanh sách sản phẩm hiện tại:")

        for i in range(len(product_list)):
            product = product_list[i]

            print(
                f"{i + 1}. Mã SP: {product['product_id']} | "
                f"Tên: {product['product_name']} | "
                f"Giá: {product['price']} | "
                f"Số lượng: {product['quantity']}"
            )

def add_product():
    product_id = input("Nhập mã sản phẩm: ").strip().upper()

    # Kiểm tra trùng mã
    if find_product(product_id) != -1:
        print("Mã sản phẩm bị trùng.")
        return

    product_name = input("Nhập tên sản phẩm: ").strip()

    try:
        price = int(input("Nhập giá sản phẩm: "))
        quantity = int(input("Nhập số lượng sản phẩm: "))

        if price <= 0 or quantity <= 0:
            print("Giá/Số lượng không hợp lệ.")
            return

    except ValueError:
        print("Giá/Số lượng không hợp lệ.")
        return

    new_product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": price,
        "quantity": quantity
    }

    product_list.append(new_product)

    print("Thêm sản phẩm thành công.")

def update_product():
    product_id = input(
        "Nhập mã sản phẩm cần cập nhật: "
    ).strip().upper()

    index = find_product(product_id)

    if index == -1:
        print("Không tìm thấy mã sản phẩm cần cập nhật!")
        return

    product_name = input(
        "Nhập tên sản phẩm mới: "
    ).strip()

    try:
        price = int(input("Nhập giá mới: "))
        quantity = int(input("Nhập số lượng mới: "))

        if price <= 0 or quantity <= 0:
            print("Giá/Số lượng không hợp lệ.")
            return

    except ValueError:
        print("Giá/Số lượng không hợp lệ.")
        return

    product_list[index]["product_name"] = product_name
    product_list[index]["price"] = price
    product_list[index]["quantity"] = quantity

    print("Cập nhật sản phẩm thành công.")

def delete_product():
    product_id = input(
        "Nhập mã sản phẩm cần xóa: "
    ).strip().upper()

    index = find_product(product_id)

    if index == -1:
        print("Không tìm thấy mã sản phẩm cần xoá!")
        return

    product_list.pop(index)

    print("Xóa sản phẩm thành công.")

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        display_products()

    elif choice == "2":
        add_product()

    elif choice == "3":
        update_product()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")