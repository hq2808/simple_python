# # Bài 1
# # rau = 15000
# # thit = 120000
# # rau_num = float(input("Khối lượng rau: "))
# # thit_num = float(input("Khối lượng thit: "))
# # print("Tổng số tiền: ", rau * rau_num + thit * thit_num)

# """
# 1.8*C + 32 = F
# """
# # C => F
# # celcius = float(input("Nhap vào nhiet do(do C): "))
# # fahrenheit = celcius * 1.8 + 32
# # print("Độ F: ", fahrenheit)

# # F => C
# # fahrenheit = float(input("Nhap vào do F: "))
# # celcius = (fahrenheit - 32)/1.8
# # print("Độ C: ", celcius)

# # x = float(input("So thu 1: "))
# # y = float(input("So thu 2: "))
# # z = float(input("So thu 3: "))

# # average = (x + y + z) / 3

# # print("Gia tri trung binh: ", average)

# # Bài 2
# # ho = input("Nhập vào họ: ")
# # ten_dem = input("Nhập vào tên đệm: ")
# # ten = input("Nhập vào tên: ")
# # day_du = ho + " " + ten_dem + " " + ten
# # day_du = day_du.upper()
# # print("Tên đầy đủ: ", day_du)

# # Bài 3
# # my_str = input("Nhập vào chuỗi: ")
# # for ch in my_str:
# #     if(ch.isdigit()):
# #         print(ch, end = " ")

# # Bài 4
# # sentence = input("Nhập vào một câu tiếng anh: ")
# # vowels = "ueoai"
# # sentence = sentence.lower();

# # count = 0

# # for char in sentence:
# #     if char in vowels:
# #         count += 1
# # print("Số lượng nguyên âm xuất hiện trong ", sentence, "là: ", count)

# # Bài 5
# # my_str = "Xin chào anh em"
# # # reverse_str = my_str[::-1]
# # # print(reverse_str)

# # reversed_str = ""
# # for char in my_str:
# #     reversed_str = char + reversed_str
# # print(reversed_str)

# # Bài 6
# # full_name = input("Nhâp vào tên file đầy đủ: ")
# # dot_position = -1
# # # i chạy từ 0 đến len(full_name) - 1
# # for i in range(len(full_name)):
# #     # Kiểm tra xem ký tự tương ứng với chỉ số index có phải dấu chấm không
# #     if full_name[i] == ".":
# #         dot_position = i

# # print("Extension là:", full_name[(dot_position + 1):])
# # print("Tên file k có extension là:", full_name[:dot_position])

# # Bài 7
# # age = 20
# # has_id = True

# # if age >= 18 and has_id == True:
# #     print("OK")
# # else:
# #     print("No")

# # Bài 8
# students = [
#     {"id": 1, "name": "Nguyen Van A", "score": {"math": 8.6, "physics": 9, "chemistry": 10}},
#     {"id": 2, "name": "Nguyen Van B", "score": {"math": 10, "physics": 9.5, "chemistry": 8.4}},
# ]

# total_math = 0
# total_phisics = 0
# total_chemistry = 0

# for stu in students:
#     total_math += stu["score"]["math"]
#     total_phisics += stu["score"]["physics"]
#     total_chemistry += stu["score"]["chemistry"]

# num_stu = len(students)

# avg_math = total_math / num_stu
# avg_phisics = total_phisics / num_stu
# avg_chemistry = total_chemistry / num_stu

# # print("Điểm trung bình môn Toán:", avg_math)
# # print("Điểm trung bình môn Lý:", avg_phisics)
# # print("Điểm trung bình môn Hóa:", avg_chemistry)

# print(f"Điểm trung bình môn Toán: {avg_math}")
# print(f"Điểm trung bình môn Lý: {avg_phisics:.1f}")
# print(f"Điểm trung bình môn Hóa: {avg_chemistry}")

from fastapi import FastAPI
from routers import users

app = FastAPI()

# include router
app.include_router(users.router)
