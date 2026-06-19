so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))

nguong_on_dinh = 20

for i in range(1, so_chi_nhanh + 1):
    print(f"Chi nhánh {i}:")

    for j in range(1, 3):
        while True:
            so_hv = int(input(f"Nhập số học viên đi học của lớp {j}: "))
            if so_hv < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break

        if so_hv == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if so_hv >= nguong_on_dinh:
            print(f"Chi nhánh {i} - Lớp {j}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {i} - Lớp {j}: Lớp cần được nhắc nhở theo dõi")