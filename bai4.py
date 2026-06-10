from datetime import datetime
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient(records, patient_id):
    patient_id = patient_id.strip().upper()

    for index in range(len(records)):
        if records[index].startswith(patient_id + "-"):
            return index

    return -1

def show_records(records):
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("--- DANH SÁCH BỆNH NHÂN ---")

    for index in range(len(records)):
        patient = records[index].split("-")
        patient_id = patient[0]
        patient_name = patient[1]
        birth_year = patient[2]
        diagnosis = patient[3]

        print(f"{index + 1}. [{patient_id}] {patient_name:<18} | Năm sinh: {birth_year} | Chẩn đoán: {diagnosis}")

def add_patient(records):
    """Thêm hồ sơ bệnh nhân."""
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient(records, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ").strip().replace("-", " ").title()
    current_year = datetime.now().year

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if birth_year.isdigit():
            birth_year = int(birth_year)

            if 1900 <= birth_year <= current_year:
                break

        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ").strip().replace("-", " ").capitalize()

    patient_record = "-".join([
        patient_id,
        patient_name,
        str(birth_year),
        diagnosis
    ])
    records.append(patient_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print(patient_record)

def update_diagnosis(records):
    """Cập nhật chẩn đoán bệnh."""
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ Bệnh nhân ---")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    index = find_patient(records, patient_id)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {patient_id}!")
        return

    patient = records[index].split("-")

    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")

    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().replace("-", " ").capitalize()

    patient[3] = new_diagnosis

    records[index] = "-".join(patient)

    print("\nCập nhật chẩn đoán thành công!")
    print(f"Dữ liệu mới được lưu:")
    print(records[index])

def age_report(records):
    current_year = datetime.now().year

    child = 0
    adult = 0
    elderly = 0

    for record in records:
        patient = record.split("-")
        age = current_year - int(patient[2])

        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            elderly += 1

    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elderly} bệnh nhân")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                show_records(patient_records)
            case "2":
                add_patient(patient_records)
            case "3":
                update_diagnosis(patient_records)
            case "4":
                age_report(patient_records)
            case "5":
                print("Thoat chuong trinh!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()