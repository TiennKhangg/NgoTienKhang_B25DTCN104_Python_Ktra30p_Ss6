# Bài 1
amount = int(input("Nhập số lượng tồn kho"))
if( amount >= 50):
    print("Hàng đầy kho")
elif(10 <= amount < 50):
    print(f"Tình trạng: Mức an toàn")
elif( amount < 10):
    print(f"Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

# Bài 2
total_error = 0
while True:
    error = int(input("Nhập số lượng hàng lỗi"))
    if(error == -1):
        break
    else:
        total_error += error
print(f"Tổng số hàng lỗi thu hồi trong ngày là : {total_error}")

# Bài 3:
amount = 100
while True:
    quality = int(input("Số lượng muốn xuất:    "))
    if(quality < 0):
        print("Không đực nhập số âm, vui lòng nhập lại!")
        quality = 0
        continue
    elif (quality > amount):
        print(f"Kho không đủ hàng, vui lòng nhập lại")
        quality = 0
        continue
    else :
        amount -= quality
        print(f"Xuất kho thành công")
        print(f"Tồn kho còn lại là: {amount}")
        break