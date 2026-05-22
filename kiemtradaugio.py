#Câu 1
inventory_quantity = int(input("Số lượng tồn kho: "))
if inventory_quantity >= 50:
    print("Tình trạng: Hàng đầy kho")
elif inventory_quantity >= 10 and inventory_quantity < 50:
    print("Tình trạng: Mức an toàn")
elif inventory_quantity < 10:
    print("Tình trạng: Sắp hết hàng cần báo cáo nhập thêm")

#Câu 2
total_defective_items = 0
i = 0
while(True):
    i += 1
    defective_items = int(input(f"Nhập số lượng hàng lỗi của quầy {i}: "))
    if defective_items == -1:
        break
    else:
        total_defective_items = total_defective_items + defective_items
print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_defective_items}")

#Câu 3
inventory = 100
while(True):
    stock_out = int(input("Nhập số lượng muốn xuất: "))
    if stock_out < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif stock_out > inventory:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    elif stock_out >= 0 and stock_out <= 100:
        inventory = inventory - stock_out
        print("Xuất kho thành công!")
        print(f"Tồn kho còn lại: {inventory}")
        break