n = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, n + 1):
    for cls in range(1, 3):

        students = input(f"Nhập số học viên đi học của chi nhánh {branch}, lớp {cls}: ")

        while not students.isdigit():
            print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            students = input(f"Nhập số học viên đi học của chi nhánh {branch}, lớp {cls}: ")

        students = int(students)

        if students == 0:
            print(f"Chi nhánh {branch} - Lớp {cls}: Lớp vắng toàn bộ")
        elif students >= 20:
            print(f"Chi nhánh {branch} - Lớp {cls}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {branch} - Lớp {cls}: Lớp cần theo dõi")