patient_name = input("Hãy nhập họ và tên bệnh nhân (VD: Ngô Việt Dũng): ")
patient_age = int(input("Hãy nhập tuổi của bệnh nhân (VD: 18): "))
spo2_level = float(input("Hãy nhập Nồng độ OXI trong máu (VD: 93%): "))
heart_rate = int(input("Hãy nhập số nhịp tim/phút (VD: 88)"))
has_insurance = input("Bạn có bảo hiểm y tế không (Yes | No): ")

if spo2_level < 0.9 or heart_rate > 120:
    text = "Báo động ĐỎ (Cấp cứu khẩn)"
elif (spo2_level >= 0.9 and spo2_level <= 0.95) or (heart_rate >= 100 and heart_rate <= 120):
    text = "Báo động VÀNG (Theo dõi sát)"
else:
    text = "XANH (Khám thường)"

Medical_fee = 500_000
if patient_age < 6 or patient_age > 80:
    Medical_fee = 0
elif has_insurance == "Yes":
    Medical_fee = Medical_fee/2

print(f"""
---- PHIẾU KHÁM BỆNH ĐIỆN TỬ ----
Họ và tên: {patient_name}
Tuổi: {patient_age}
Nồng độ OXI trong máu: {spo2_level}
Nhịp tim: {heart_rate}
Bảo hiểm y tế: {has_insurance}
Phân luồng y khoa: {text}
Chi phí tạm ứng: {Medical_fee} đồng


patient_name: {type(patient_name)}
patient_age: {type(patient_age)}
spo2_level: {type(spo2_level)}
heart_rate: {type(heart_rate)}
has_insurance: {type(has_insurance)}
""")