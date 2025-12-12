# r - read
# file_obj = open("my_file.txt") #rt
# content = file_obj.read()
# print(content)
# file_obj.close()
# context manager ***
# with open("my_file.txt") as file_obj:
#     content = file_obj.read() # readline(), .readlines()
#     print(content)

# w - write, có rồi thì xóa nội dung rồi ghi đè, chưa có thì tạo mới
# with open("new_file.txt", "w") as f:
#     f.write("I work as an AI engineer!")

# a - append, tao file neu chua tồn tại
# with open("new_file.txt", "a") as f:
#     f.write("\nI love my job")

# x - create, trả về lỗi nếu file tồn tại
with open("new_file_1.txt", "x") as f:
    pass

# t - text - default value. Text mode 
# b - Binary