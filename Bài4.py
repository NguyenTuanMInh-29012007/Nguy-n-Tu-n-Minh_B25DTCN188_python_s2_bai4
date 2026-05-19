# phân tích
# input: tuổi, huyết áp âm thu, đường huyết (int)
# điều kiện : tuổi < 75 và > 0, 90 <= huyết áp <= 140 , đường huyết < 150
# output: thỏa mãn tất cả => đủ điều kiện , trượt 1 cái => không đủ điều kiện

# có 2 cách thì em chọn cách 1 kết hợp điều kiện với toán tử 
# giải thích: nhìn nó ngắn gọn, logic hơn và xử lý được luồng chạy tương tự và đưa ra kết quả chính xác

age = int(input("Nhập tuổi: "));
systolic_blood_pressure = int(input("Nhập huyết áp tâm thu (90-140mmHg): "))
blood_sugar = int(input("Nhập đường huyết (<150mg/dL): "))


if (age < 0 or systolic_blood_pressure < 0 or blood_sugar < 0):
    print("dữ liệu nhập không hợp lệ!")
else:
    if age < 75 and (systolic_blood_pressure >= 90 and systolic_blood_pressure <= 140) and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
