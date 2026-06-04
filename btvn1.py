# lí do hai dòng lệnh raw_diagnosis.strip() và raw_diagnosis.title() trong hàm không hề làm thay đổi giá trị của biến raw_diagnosis:
# các phương thức xử lí chuỗi như .strip() và .title() không hề chỉnh sửa chuỗi gốc mà chúng trả về chuỗi mới

# Để các hàm xử lý chuỗi ở trên thực sự phát huy tác dụng và chuỗi mới được lưu lại, ta cần sửa lại cú pháp bằng cách gán kết quả cho một biến mới
# Phương thức extend() của list như là 1 phương thức dùng để tách chuỗi: là lí do chính khiến cho kết quả in ra các kí tự rời rạc

# Để khắc phục lỗi "vỡ vụn" chữ cái và đưa nguyên vẹn một chuỗi (ví dụ: "Viem Phe Quan") vào danh sách, ta cần thay thế extend() bằng phương thức:
# strip() và title()
patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
    raw_diagnosis = raw_diagnosis.strip().title()
    
    current_list.append(raw_diagnosis)
    return current_list

new_diagnosis = "   viEm phE QUan  "

updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)