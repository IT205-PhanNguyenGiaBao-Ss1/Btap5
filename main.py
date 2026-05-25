print("===== HỆ THỐNG TIẾP NHẬN SINH HIỆU =====")
patient_id = input("Nhập mã bệnh nhân: ")
temperature = float(input("Nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập nhịp tim: "))

print("\n===== THÔNG TIN SINH HIỆU =====")
print("Mã bệnh nhân :", patient_id)
print("Nhiệt độ     :", temperature)
print("Nhịp tim     :", heart_rate)

print("\n===== KIỂM TRA DỮ LIỆU =====")
print("Kiểu nhiệt độ :", type(temperature))
print("Kiểu nhịp tim :", type(heart_rate))