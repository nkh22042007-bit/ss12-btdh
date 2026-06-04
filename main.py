staff_list = []
id = 101

while True:
    print("-" * 40)
    print("Quản Lý Nhân Sự - STAFF MANAGER")
    print("-" * 40)
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Xóa khỏi hệ thống")
    print("4. Thoát chương trình")

    while True:
        choice = int(input("Chọn chức năng muốn sử dụng: "))
        if choice < 1 or choice > 4:
            print("Nhập sai, nhập lại!!")
            continue
        break

    match choice:
        case 1:
            print("-------Thêm Nhân Viên Mới-------")

            while True:
                name = input("Nhập tên nhân viên mới: ").strip()
                if not name:
                    print("Vui lòng nhập tên nhân viên mới!")
                    continue
                break

            while True:
                salary_input = input("Nhập vào mức lương của nhân viên mới: ")
                if not salary_input:
                    print("Mức lương không được để trống")
                    continue

                salary = float(salary_input)
                if salary <= 0:
                    print("Mức lương phải lớn hơn 0")
                    continue
                break

            new_employee = {"id": id, "name": name, "salary": salary}
            staff_list.append(new_employee)
            print("Thêm nhân viên thành công!")
            id += 1

        case 2:
            print("----Danh Sách Nhân Viên----")
            if not staff_list:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print(f"{'ID':<10} | {'TÊN NHÂN VIÊN':<25} | {'MỨC LƯƠNG':<12}")
                print("-" * 55)

                for emp in staff_list:
                    print(f"{emp['id']:<10} | {emp['name']:<25} | {emp['salary']:<12.1f}")

                print("-" * 55)

        case 3:
            if not staff_list:
                print("Chưa có nhân viên nào để xóa")
                continue

            del_id = int(input("Nhập ID nhân viên muốn xóa: "))

            employee_found = False
            for emp in staff_list:
                if emp["id"] == del_id:
                    staff_list.remove(emp)
                    print("Đã xóa nhân viên thành công!")
                    employee_found = True
                    break

            if not employee_found:
                print("Không tìm thấy nhân viên!")

        case 4:
            print("Thoát chương trình!")
            break