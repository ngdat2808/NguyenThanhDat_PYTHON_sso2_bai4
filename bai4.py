
age = int(input('Nhập vào tuổi của bạn : '))
Systolic_Blood_Pressure = int(input('Nhập vào huyết áp tâm thu : '))
Blood_Sugar = int(input('Nhập vào đường huyết : '))


if age < 0 or Systolic_Blood_Pressure < 0 or Blood_Sugar < 0:
    print('Dữ liệu nhập vào không hợp lệ')
else:

    if age < 75 and (90 <= Systolic_Blood_Pressure <= 140) and Blood_Sugar < 150:
        print('ĐỦ ĐIỀU KIỆN PHẪU THUẬT')
    else:
        print('TỪ CHỐI PHẪU THUẬT')