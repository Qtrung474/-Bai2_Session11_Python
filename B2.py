# Dictionary employee gồm những key nào?
# Dictionary ban đầu gồm 4 key: "employee_id", "full_name", "department", và "status".
# Vì sao dòng sau gây lỗi? employee_id = employee[0]
# Trong Python, dictionary lưu trữ dữ liệu theo cặp key-value và truy cập thông qua key chứ không qua chỉ số (index).
# Việc gọi employee[0] khiến hệ thống tìm kiếm một key mang giá trị số 0, vì key này không tồn tại nên chương trình báo lỗi KeyError.
# Dictionary có truy cập phần tử bằng index giống list không?
# Không.
# Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# employee_id = employee["employee_id"]
# Vì sao dòng sau gây lỗi? full_name = employee["name"]
# Vì key "name" không hề tồn tại trong dictionary employee.
# Key đúng để lấy họ tên nhân viên là gì?
# Key chính xác là "full_name".
# Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên? employee["employee_status"] = "official"
# Dòng lệnh này không cập nhật key cũ mà lại tạo ra thêm một key hoàn toàn mới tên là "employee_status" trong dictionary,
# do đó trạng thái cũ vẫn được giữ nguyên.
# Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# Cần gọi chính xác key đang lưu trạng thái là "status".
# Vì sao dòng sau gây lỗi? employee.append("base_salary", 15000000)
# Phương thức .append() chỉ dành cho kiểu dữ liệu List. Cố gắng sử dụng phương thức này trên Dictionary sẽ sinh ra lỗi 
# AttributeError.
# Dictionary có phương thức append() không?
# Không.
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
# employee["base_salary"] = 15000000
# Vì sao dòng sau gây lỗi? del employee["team"]
# Vì bạn đang cố xóa một key ("team") không tồn tại trong dictionary employee.
# Muốn xóa thông tin phòng ban, cần dùng key nào?
# Cần dùng key "department".

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)