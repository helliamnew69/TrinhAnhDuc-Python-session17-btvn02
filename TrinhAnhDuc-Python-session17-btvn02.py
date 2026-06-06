import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels():
    """
    Hiển thị tem nhãn sản phẩm.
    """
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {code:<10} | "
        "Tên: {name:<20} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in product_list:
        try:
            parts = product.split("-")

            if len(parts) != 4:
                print(
                    f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu"
                )
                continue

            code, name, price, rating = parts

            if not price.isdigit():
                print(
                    f"Bỏ qua sản phẩm {code} do dữ liệu giá không hợp lệ"
                )
                continue

            data = {
                "code": code,
                "name": name,
                "price": f"{int(price):,}",
                "rating": rating
            }

            print(template.format_map(data))

        except IndexError:
            print("Dữ liệu sản phẩm bị lỗi.")


def product_sort_key(product):
    """
    Trả về key dùng cho sort.
    Rating giảm dần, giá tăng dần.
    """
    parts = product.split("-")

    if len(parts) != 4:
        raise ValueError("Sai cấu trúc dữ liệu")

    code, name, price, rating = parts

    if not price.isdigit():
        raise ValueError("Giá không hợp lệ")

    return (-float(rating), int(price))


def sort_products():
    """
    Sắp xếp sản phẩm.
    """
    print("\n--- SẮP XẾP SẢN PHẨM ---")

    valid_products = []

    for product in product_list:
        try:
            product_sort_key(product)
            valid_products.append(product)

        except (ValueError, IndexError):
            code = product.split("-")[0]
            print(
                f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu"
            )

    valid_products.sort(key=product_sort_key)

    product_list.clear()
    product_list.extend(valid_products)

    print("Đã sắp xếp thành công! Cập nhật danh sách:\n")

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")


def calculate_total_value():
    """
    Tính tổng giá trị kho bằng reduce.
    """
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for product in product_list:
        try:
            parts = product.split("-")

            if len(parts) != 4:
                code = parts[0]
                print(
                    f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu"
                )
                continue

            price = parts[2]

            if not price.isdigit():
                print(
                    f"Bỏ qua sản phẩm {parts[0]} do dữ liệu giá không hợp lệ"
                )
                continue

            prices.append(int(price))

        except IndexError:
            pass

    if not prices:
        total = 0
    else:
        total = functools.reduce(
            lambda acc, x: acc + x,
            prices
        )

    print(
        f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND."
    )


def show_menu():
    """
    Hiển thị menu.
    """
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")


def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            display_labels()

        elif choice == "2":
            sort_products()

        elif choice == "3":
            calculate_total_value()

        elif choice == "4":
            print("\nĐóng hệ thống thành công!")
            break

        else:
            print("\nLựa chọn không hợp lệ!")


main()