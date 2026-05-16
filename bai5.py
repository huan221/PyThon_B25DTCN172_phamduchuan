# Nhập chuỗi từ người dùng
num_str = input("Nhập một chuỗi số (0 hoặc 1): ")

# Chuyển sang int rồi sang bool
num_bool = bool(int(num_str))

# In kết quả
print("Giá trị boolean sau khi chuyển đổi là:", num_bool)