# Phân tích
# Input
# Số lượng phòng học: số nguyên
# Số hàng ghế của từng phòng: số nguyên
# Số ghế trên mỗi hàng: số nguyên

# Output
# Nếu dữ liệu hợp lệ: in sơ đồ chỗ ngồi bằng dấu * theo đúng số hàng và số ghế.
# Nếu dữ liệu không hợp lệ: in thông báo

# Giải pháp
# Dùng vòng lặp for để duyệt qua từng phòng học
# Với mỗi phòng:
# Kiểm tra dữ liệu nhập (số hàng, số ghế).
# Nếu hợp lệ -> in sơ đồ bằng vòng lặp lồng nhau
# Nếu không hợp lệ -> xử lý theo edge case
# Nếu gặp phòng quá lớn -> dừng toàn bộ chương trình.

# Pseudocode
# nhập số lượng phòng
# nếu số lượng phòng <= 0:
#     in "Số lượng phòng học không hợp lệ"
#     kết thúc

# for mỗi phòng từ 1 đến số lượng phòng:
#     nhập số hàng
#     nhập số ghế
#     nếu số hàng <= 0 hoặc số ghế <= 0:
#         in "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
#         tiếp tục phòng tiếp theo
#     nếu số hàng > 10 hoặc số ghế > 10:
#         in "Phòng quá lớn. Dừng nhập dữ liệu"
#         kết thúc chương trình
#     in sơ đồ bằng vòng lặp:
#         for i in range(số hàng):
#             in "*" lặp lại số ghế lần

room_count = int(input("nhập số lượng phòng học cần kiểm tra: "))
if room_count <= 0:
    print("số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"\nphòng học {room}:")
        rows = int(input("nhập số hàng ghế: "))
        seats = int(input("nhập số ghế trên mỗi hàng: "))
        if rows <= 0 or seats <= 0:
            print("dữ liệu phòng học không hợp lệ, bỏ qua phòng này")
            continue
        if rows > 10 or seats > 10:
            print("phòng quá lớn, dừng nhập dữ liêu")
            break
        for i in range(rows):
            print("*" * seats)