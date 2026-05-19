#phân tích lỗi : Đặc điểm của input bất kì dữ liệu nào nhập vào đều được lưu ở kiểu dữ liệu str 
# vì vậy khi nhập 66.5 hệ thống sẽ mặc định đó là kiểu dữ liệu chuỗi 
#Giải pháp ép kiểu dữ liệu khi in ra cân nặng là float 
print ("____HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ____")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("__ KIỂM TRA DỮ LIỆU LƯU TRỮ ___")
print (f"Bệnh nhân : {name_patient}")
print (f"Cân nặng đã nhập : {(weight)}")

#Trường hớp nhóm IT viết thêm dòng này để kiểm tra kiểu dữ liệu của cân nặng
print (f"CẢNH BÁO KIỂU DỮ LIỆU ĐANG LƯU LÀ : {type(weight)}")