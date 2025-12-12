# Nhận hàm làm đối số
# def cal_sum(nums): # Hàm thông thường
#     return sum(nums)

# def higher_order_func(my_func, my_list): # cal_sum sẽ chính là tham số được truyền vào cho my_func
#     my_sum = my_func(my_list)
#     return my_sum

# my_result = higher_order_func(cal_sum, [3, 4, 5])
# print(my_result)

# Trả về hàm số
# def cal_min(a, b):
#     if a < b:
#         return a
#     else:
#         return b

# def cal_max(a, b):
#     if a > b:
#         return a
#     else:
#         return b
# # đi tạo higher order function và trong này trả về hàm thông thường
# def higher_order_func(cal_name):
#     if cal_name == "min":
#         return cal_min # Trả về tên function ở trên
#     elif cal_name == "max":
#         return cal_max # Trả về tên function ở trên
    
# # # Muốn tính min, max của 2 số
# my_min = higher_order_func("min")
# print(my_min(3, 5))
# my_max = higher_order_func("max")
# print(my_max(3, 5))


# Decorators
# thông thường
# wrapper(hàm bao) và wrapped(hàm được bao)

# dùng higher order function để thay đổi tính năng của wrapped
def decorator_exaple(func):
    def wrapper():
        print("Trước khi func được gọi")
        func()
        print("Sau khi func được gọi")
    return wrapper

@decorator_exaple # chỉ sử dụng khi áp dụng decorator
def say_hello():
    print("Hello")

# Sử dụng higher order function nguyên bản
# my_func = decorator_exaple(say_hello)
# my_func()

# Sử dụng decorator
say_hello() # gọi trực tiếp hàm được bao

"""
say_hello() nó tương đương với decorator_example(say_hello)
say_hello = decorator_example(say_hello)

say_hello() = wrapper()
"""

# Decorator có đối số
# def decorator_func(func):
#     def wrapper(name, age):
#         print("Before the function is called")
#         func(name, age)
#         print("After the function is called")

#     return wrapper

# def say_hello(name, age):
#     print(f"Hello {name}, you are {age} years old.")

# my_func = decorator_func(say_hello)
# my_func("hung", 123)

def decorator_func(func):
    def wrapper(name, age):
        print("Before the function is called")
        func(name, age)
        print("After the function is called")

    return wrapper

@decorator_func
def say_hello(name, age):
    print(f"Hello {name}, you are {age} years old.")

say_hello("hung", 123)