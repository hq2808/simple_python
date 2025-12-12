"""Xử lý ngoại lệ"""
# my_dict = {"age": 10, "name": "Hung"}
# try:
#     result = 10/0
#     # my_value = my_dict["add"]
# except ZeroDivisionError: 
#     print("Lỗi chia cho 0")
# except KeyError:
#     print("Lỗi key error")
# print("Bye bye")

try:
    num = int(input("Nhập vào một số: "))
    result = 100 / num
except ZeroDivisionError:
    print("Không thể chia cho 0")
except ValueError:
    print("Nhập sai rồi, hãy nhập 1 số thôi!")
else:
    print("Nhập số ok, phép chia ok")
finally:
    print("Đi vào đây bất kể có lỗi hay không")