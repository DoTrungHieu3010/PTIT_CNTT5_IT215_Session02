from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_all_students():
    return students

# Endpoint hiện tại trong source code
# GET /student 

# Lý do gọi GET /students bị lỗi Not Found
# Vì đường dẫn trong code định nghĩa là /student hệ thống không tìm thấy URL nào khớp chính xác với /students nên báo lỗi không tồn tại

# Lý do tên /student chưa phù hợp
# đường dẫn lấy danh sách tập hợp dữ liệu phải dùng danh từ số nhiều, dùng số ít dễ gây hiểu lầm là chỉ lấy thông tin của một sinh viên cụ thể

# Lý do dòng return students[0] bị sai nghiệp vụ
# Vì students[0] chỉ trả về phần tử đầu tiên trong danh sách trong khi khách hàng yêu cầu API phải trả về toàn bộ danh sách sinh viên

# API đúng theo yêu cầu khách hàng
# GET /students