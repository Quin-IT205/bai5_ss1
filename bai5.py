full_name = input('Nhập họ tên:');
patient_id = input('Nhập mã bệnh nhân:');
temperature = float(input('Nhập vào nhiệt độ:'));
heart_rade = int(input('Nhập nhịp tim:'));
weight = float(input('Nhập cân nặng:'))

print('--PHIẾU KHÁM BỆNH ĐIỆN TỬ--')
print('Tên bệnh nhân :', full_name);
print('=> Kiểu dữ liệu hệ thống ghi nhận :', type(full_name));
print('Mã bệnh nhân:', patient_id);
print('=> Kiểu dữ liệu hệ thống ghi nhận :', type(patient_id));
print('Nhiệt độ:', temperature);
print('=> Kiểu dữ liệu hệ thống ghi nhận :', type(temperature));
print('Nhịp tim:', heart_rade);
print('=> Kiểu dữ liệu hệ thống ghi nhận :', type(heart_rade));
print('Cân nặng:', weight);
print('=> Kiểu dữ liệu hệ thống ghi nhận :', type(weight));