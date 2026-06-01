""" 
1. Input / Output
    Dữ liệu ban đầu: Danh sách cart_items chứa các dict gồm các key: id (str), name (str), number (int), price (int).
    Input: * Chuỗi lựa chọn menu (choice: str).
        Thông tin nhập liệu: Mã SP (id), Tên (name), Số lượng (number), Đơn giá (price).
    Output: * Chi tiết giỏ hàng kèm Thành tiền, Tổng số lượng, Tổng tiền.
        Thông báo kết quả thao tác hoặc thông báo lỗi trực quan.

2. Edge Cases
    Bẫy 1: Sử dụng câu lệnh điều kiện if price < 0 or quantity <= 0:.
        Nếu vi phạm, thông báo lỗi và dùng continue để hủy thao tác, quay về menu.
    Bẫy 2: Dùng biến cờ hiệu found = False (hoặc delete_index = -1) khi tìm kiếm.
        Nếu kết thúc vòng lặp mà trạng thái không đổi, in thông báo: "Mã sản phẩm không tồn tại trong giỏ hàng.".
    Bẫy 3: Đọc lựa chọn ở dạng chuỗi (str). Dùng match choice: với các trường hợp "1" đến "5". Các trường hợp nhập chữ hoặc số khác sẽ rơi vào case _:
        để báo lỗi, tránh sập chương trình.
"""

cart_items = [
    {
        "id": "P001", 
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]

while True:
    print("\n=============================================")
    print("        HỆ THỐNG QUẢN LÝ GIỎ HÀNG SHOPEE       ")
    print("=============================================")
    print("1. Xem chi tiết giỏ hàng và tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("=============================================")
    
    # Nhập lựa chọn dưới dạng chuỗi để tránh bị sập chương trình khi gõ chữ
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    match choice:
        case "1":
            if len(cart_items) == 0:
                print("Giỏ hàng của bạn hiện đang trống.")
            else:
                print("\n--- CHI TIẾT GIỎ HÀNG ---")
                total_quantity = 0
                total_price = 0
                index = 1
                
                for item in cart_items:
                    subtotal = item["number"] * item["price"]
                    total_quantity += item["number"]
                    total_price += subtotal
                    
                    print(f"{index}. Mã SP: {item['id']} | Tên: {item['name']} | Số lượng: {item['number']} | Giá: {item['price']} | Thành tiền: {subtotal}")
                    index += 1
                
                print("---------------------------------------------")
                print(f"-> Tổng số lượng sản phẩm: {total_quantity}")
                print(f"-> Tổng tiền thanh toán: {total_price}đ")
                
        case "2":
            new_item_id = input("Nhập mã sản phẩm cần thêm: ").strip()

            found = False
            duplicate_product = {}
            
            for product in cart_items:
                if product["id"] == new_item_id:
                    duplicate_product = product
                    found = True
                    break
        
            if found == True:
                quantity = int(input("Mã sản phẩm đã tồn tại! Nhập số lượng muốn cộng thêm: "))
                if quantity <= 0:
                    print("Số lượng nhập vào không hợp lệ!")
                    continue
                
                duplicate_product["number"] += quantity
                print("Cập nhật cộng dồn số lượng thành công!")

            else:
                product_name = input("Nhập tên sản phẩm mới: ").strip()
                price = int(input("Nhập giá bán sản phẩm: "))
                quantity = int(input("Nhập số lượng sản phẩm: "))
                
                if price < 0 or quantity <= 0:
                    print("Giá hoặc số lượng không hợp lệ!")
                    continue
                    
                new_product = {
                    "id": new_item_id,       
                    "name": product_name,    
                    "number": quantity,      
                    "price": price           
                }
                cart_items.append(new_product)
                print("Thêm sản phẩm mới vào giỏ hàng thành công!")

        case "3":
            update_id = input("Nhập mã sản phẩm cần thay đổi số lượng: ").strip()
            
            found = False
            target_product = {}
            
            for product in cart_items:
                if product["id"] == update_id:
                    target_product = product
                    found = True
                    break
                    
            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
                continue
                
            new_quantity = int(input("Nhập số lượng mới: "))
            if new_quantity <= 0:
                print("Số lượng phải lớn hơn 0!")
                continue
                
            target_product["number"] = new_quantity
            print("Cập nhật số lượng mới thành công!")

        case "4":
            delete_id = input("Nhập mã sản phẩm muốn xóa: ").strip()
            
            delete_index = -1
            for i in range(len(cart_items)):
                if cart_items[i]["id"] == delete_id:
                    delete_index = i
                    break
                    
            if delete_index == -1:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
                continue
                
            cart_items.pop(delete_index)
            print(f"Đã xóa hoàn toàn sản phẩm {delete_id} ra khỏi giỏ hàng.")

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại từ 1 đến 5!")