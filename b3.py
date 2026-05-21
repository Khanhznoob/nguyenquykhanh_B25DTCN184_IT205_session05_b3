# input: số phòng, số hàng, số ghế (int)
# output: sơ đồ dấu * hoặc thông báo lỗi

# pseudo:
# nhập số phòng nếu <= 0 thì báo lỗi và dừng
# lặp từng phòng: nhập hàng và ghế nếu <= 0 thì bỏ qua nếu > 10 thì dừng rồi in *

total_rooms = int(input("Nhập số lượng phòng học: "))
if total_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")

else:
    for room in range(total_rooms):
        print(f"\nPhòng học {room + 1}")

        rows = int(input("Nhập số hàng ghế: "))
        seats = int(input("Nhập số ghế mỗi hàng: "))

        if rows <= 0 or seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")

        if rows > 10 or seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        for i in range(rows):
            for j in range(seats):
                print("*", end="")
            print()