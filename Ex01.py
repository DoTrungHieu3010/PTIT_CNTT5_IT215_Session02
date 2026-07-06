from fastapi import FastAPI
app = FastAPI()
students = ["An", "Bình", "Cường"]
@app.get("/students")
def get_students():
    return students

# Trace luồng xử lý khi gọi /getStudents
# Frontend gửi yêu cầu -> FastAPI tiếp nhận -> Xử lý dữ liệu bên trong hàm -> Trả về kết quả

# FastAPI không nên trả về string trong API JSON
# Vì làm thế dữ liệu sẽ bị mất đi cấu trúc dữ liệu ban đầu và sẽ không thể dùng được các hàm chức năng

# lỗi trong thiết kế REST endpoint
# Trong bài đã sử dụng động từ để làm đường dẫn, đường dẫn chỉ nên đại diện cho dữ liệu và sử dụng danh từ số nhiều

