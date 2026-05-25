""" 
    Phân tích và thiết kế giải pháp:
    + Input: 
        + Nhập số lượng phiếu đăng ký cần xử lý
        + Nhập chuỗi theo chuỗi định dạng 
    + output: 
        + sau khi nhập ra thì sẽ in ra phiếu thông tin đã được định dạng
    Đề xuất giải pháp:
        Ở phần số lượng ta sẽ cho người dùng nhập số lượng đăng ký
        + nếu người dùng nhập số lượng đăng ký < 0 
        => Thông báo và kết thúc
        khi nhập đúng ta sử dụng vòng for để nhập thông tin và in ra phiếu thống tin
    Thiết kế thuật toán:
        + KHi vào sẽ thống báo cho người dùng hệ thống và cho người dùng nhập số lươngj
        phiếu đăng ký cần được phải xử lý
        + EDGE CASE KHI NHẬP SAI DỮ LIỆU: NHƯ NHẬP < 0
        => Thông báo cho người dùng và kết thúc
        + Nếu đúng thì ta sẽ sử dụng vòng for và thông báo cho người dùng
        nhập chuỗi người dùng để tạo phiếu 
        + EDGE CASE:
        + NẾU NGƯỜI DÙNG NHẬP SAI CHUỖI THIẾU "|" => THÔNG BÁO LỖI VÀ BỎ QUA PHIẾU ĐỐ
        + NẾU NGƯỜI DÙNG NHẬP EMAIL THIẾU @ => THỐNG BÁO LỖI VÀ BỎ QUA PHIẾU ĐÓ
        + NẾU NGƯỜI DÙNG NHẬP MÃ HỌC VIÊN NHỎ HƠN 5 KÝ TỰ => THÔNG BÁO LỖI VÀ BỎ QUA PHIẾU ĐÓ
    + NẾU qua hết EDGE CASE => Sẽ cộng vào biến chuỗi (Phiếu in sẽ ở cuối cùng) 
    => Cuối cùng in ra phiếu báo cáo
"""
import time 
total_Student = ""
message = "LƯU Ý : KHI NHẬP SẼ NHẬP THEO FORMAT: Họ và tên | Tên khóa học | Mã học viên | Email "
print("=== HỆ THỐNG RIKKEI SIÊU CẤP NHẬP THÔNG TIN ===")
try:
    count_registration_form = int(input("Vui lòng chọn số lượng phiếu đăng ký: "))
except:
    print("Lỗi: Kiểu dữ liệu không hợp lệ !")
    exit()
    
if(count_registration_form <= 0):
    print("Số lượng phiếu đăng ký không hợp lệ !")
    exit()

print()
for letter in message:
    print(letter, end = "", flush = True)
    time.sleep(0.06)
print()
for i in range(count_registration_form):
    print(f"Phiếu đăng ký thứ {i+1} \n")
    student_input = input("Vui lòng nhập chuỗi định dạng như trên: ")
    
    if (student_input.count("|") != 3):
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue 
    
    parts = student_input.split("|")
    if ("@" not in parts[3].strip()):
        print("Email không hợp lệ. Bỏ qua phiếu này")
        continue 
    
    if(len(parts[2].strip()) < 5):
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue 
    total_Student += f"""\nHọc viên: {parts[0].strip().title()} \nKhóa học: {parts[1].strip().title()}\nMã học viên: {parts[2].strip().upper()}\nEmail: {parts[3].strip().lower()}\nMã xác nhận: {parts[2].strip().upper()[0:2] + "_" + parts[1].strip().upper()} \n"""
    
    
print()
print("==== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA ====")
print(total_Student)
print()
    