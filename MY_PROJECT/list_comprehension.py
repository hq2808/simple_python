# tạo list mới từ list cũ
# lst = [1, 2, 3, 4, 5]
# new_lst = []
# for x in lst:
#     new_lst.append(x ** 2)
# print(new_lst)

# comprehension
# new_lst = [x ** 2 for x in lst]
# print(new_lst)

# new_lst = [x for x in lst if x % 2 != 0]  # [1, 3, 5]
# new_lst = [x if x % 2 == 0 else x + 2 for x in lst]  # [3, 2, 5, 4, 7]
# print(new_lst)

# Multiple loops
# nested_lst = [[i for i in range(5)] for _ in range(5)]
# print(nested_lst)

arr_2d = [
    [1, 3, 4],
    [3, 5, 6],
    [7, 7, 9]
]
# fatten_lst = [num for row in arr_2d for num in row]
# print(fatten_lst)

new_lst = []
for row in arr_2d:
    for num in row:
        new_lst.append(num)
print(new_lst)

