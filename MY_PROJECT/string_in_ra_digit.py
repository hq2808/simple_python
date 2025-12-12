

"""
AI Coding: in ra tất cả các kí tự trong string (chuỗi) mà là chữ số
.isdigit()

"Kí tự" trong Python là string có chiều dài bằng một, ví dụ "a", "3"
"""

my_str = input("Nhập vào một chuỗi string: ")

for char in my_str:
    #NOTE: kiểm tra xem char có phải là chữ số hay không, nếu đúng thì in ra
    if char.isdigit():
        # print(char)
        #NOTE: thêm một cái argument end=" "
        print(char, end=" ")



