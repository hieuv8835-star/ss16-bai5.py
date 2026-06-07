er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def find_patient_index(patients, er_id):
    er_id = er_id.strip().upper()

    for i, p in enumerate(patients):
        parts = p.split("|")
        if parts[0].strip().upper() == er_id:
            return i
    return -1


def extract_vital_value(vital_string):
    return float(vital_string.split(":")[1])


def display_dashboard(patients):
    print("--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")

    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    for i, p in enumerate(patients, 1):
        parts = p.split("|")
        print(f"{i}. [{parts[0]}] {parts[1]:<18} | Nhịp tim: {parts[2].split(':')[1]} bpm | Nhiệt độ: {parts[3].split(':')[1]} °C")

    print("-----------------------------------------------------------------")


def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()
    if er_id == "":
        print("Mã ER không được để trống!")
        return

    if find_patient_index(patients, er_id) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()
    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    hr = input("Nhập nhịp tim HR: ").strip()
    if not hr.isdigit() or int(hr) <= 0:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
        return

    temp = input("Nhập nhiệt độ TEMP: ").strip()
    try:
        temp_val = float(temp)
        if temp_val < 36.5:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return
    except:
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        return

    record = f"{er_id}|{name}|HR:{hr}|TEMP:{temp}"
    patients.append(record)

    print("Tiếp nhận ca cấp cứu mới thành công!")


def update_vitals(patients):
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")

    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()

    idx = find_patient_index(patients, er_id)

    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    parts = patients[idx].split("|")

    print("Tìm thấy bệnh nhân:", parts[1])
    print("Sinh hiệu hiện tại:", parts[2], "|", parts[3])

    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice not in ["1", "2"]:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")
        return

    if choice == "1":
        new_hr = input("Nhập nhịp tim mới: ").strip()
        if not new_hr.isdigit() or int(new_hr) <= 0:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            return
        parts[2] = f"HR:{new_hr}"

    else:
        new_temp = input("Nhập nhiệt độ mới: ").strip()
        try:
            val = float(new_temp)
            if val < 36.5:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
                return
        except:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return
        parts[3] = f"TEMP:{new_temp}"

    patients[idx] = "|".join(parts)
    print("Cập nhật thành công!")


def trigger_red_alert(patients):
    print("!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    danger_list = []

    for p in patients:
        parts = p.split("|")

        hr = extract_vital_value(parts[2])
        temp = extract_vital_value(parts[3])

        if hr > 100 or temp >= 39.0:
            danger_list.append(parts)

    if len(danger_list) == 0:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    for i, d in enumerate(danger_list, 1):
        print(f"{i}. [{d[0]}] {d[1]} | {d[2]} | {d[3]} | CẦN XỬ LÝ KHẨN CẤP")

    print("-" * 53)
    print("Tổng số ca nguy kịch:", len(danger_list))


def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    idx = find_patient_index(patients, er_id)

    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    name = patients[idx].split("|")[1]
    patients.pop(idx)

    print(f"Đã chuyển khoa thành công cho bệnh nhân {name}!")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")

        choice = input("Chọn chức năng (1-6): ").strip()

        if not choice.isdigit():
            print("Lựa chọn không hợp lệ!")
            continue

        choice = int(choice)

        if choice == 1:
            display_dashboard(er_patients)
        elif choice == 2:
            admit_patient(er_patients)
        elif choice == 3:
            update_vitals(er_patients)
        elif choice == 4:
            trigger_red_alert(er_patients)
        elif choice == 5:
            discharge_patient(er_patients)
        elif choice == 6:
            print("Kết thúc ca trực. Cảm ơn bác sĩ!")
            break
        else:
            print("Lựa chọn không hợp lệ!")


main()