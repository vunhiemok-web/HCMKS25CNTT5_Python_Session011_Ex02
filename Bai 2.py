# Câu hỏi,Trả lời
# Dictionary employee gồm những key nào?
# """employee_id"", ""full_name"", ""department"", ""status"""

# Vì sao dòng employee_id = employee[0] gây lỗi?
# Dictionary không hỗ trợ truy cập bằng index (như list/tuple). 
# Dùng index sẽ gây KeyError.

# Dictionary có truy cập phần tử bằng index giống list không?
# "Không. Dictionary truy cập bằng key, không phải index."

# "Muốn lấy mã nhân viên ""NV001"", cần viết lệnh như thế nào?"
# "employee_id = employee[""employee_id""]"

# "Vì sao dòng full_name = employee[""name""] gây lỗi?"
# "Key ""name"" không tồn tại trong dictionary."

# Key đúng để lấy họ tên nhân viên là gì?
# """full_name"""

# "Vì sao dòng employee[""employee_status""] = ""official"" chưa cập nhật đúng trạng thái?"
# "Dùng sai key. Key ""employee_status"" không tồn tại, thay vì key ""status"" đã có sẵn."

# "Muốn cập nhật trạng thái nhân viên, cần dùng key nào?"
# """status"""

# "Vì sao dòng employee.append(""base_salary"", 15000000) gây lỗi?"
# Dictionary không có phương thức append().

# Dictionary có phương thức append() không?
# Không. append() chỉ dùng cho list.

# "Muốn thêm lương cơ bản base_salary bằng 15.000.000, cần viết lệnh như thế nào?"
# "employee[""base_salary""] = 15000000"

# "Vì sao dòng del employee[""team""] gây lỗi?"
# "Key ""team"" không tồn tại trong dictionary."

# "Muốn xóa thông tin phòng ban, cần dùng key nào?"
# """department"""

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee.get("employee_id")

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
