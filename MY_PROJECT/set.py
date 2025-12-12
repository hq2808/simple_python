# Khởi tạo
# my_set = set()
# my_set = {'a', 'b'}
# print(my_set)
# print(type(my_set))

# 1. Không cho phép các phần tử lặp lại
# my_set = {'a', 'b', 'a'}
# print(my_set) 

# 2. check set là unorder(mỗi lần chạy lại thứ tự sẽ khác nhau)
# my_set = {'a', 'b', 'c', 'd'}
# for item in my_set:
#     print(item)

# Update set
# my_set = {'a', 'b', 'c', 'd'}
# # my_set.add('e')
# my_set.discard('a')
# print(my_set)

# Thao tác với 2 hay nhiều sets, xem thêm sơ đồ Venn
my_set_1 = {'a', 'b', 'c', 'd'}
my_set_2 = {'c', 'd', 'e', 'f'}
# giao, hợp, lấy các phần tử chỉ nằm ở mỗi set
# new_set = my_set_1.intersection(my_set_2) # Giao
# new_set = my_set_1.union(my_set_2) # hợp
# new_set = my_set_1.symmetric_difference(my_set_2) # các phần tử chỉ nằm ở mỗi set
# new_set = my_set_1.difference(my_set_2) # chỉ thuộc set_1

# tạo set mới và 2 set ban đầu giữ nguyên
# new_set = my_set_1 & my_set_2 # Giao
# new_set = my_set_1 | my_set_2 # hợp 
# new_set = my_set_1 ^ my_set_2 # các phần tử chỉ nằm ở mỗi set
new_set = my_set_1 - my_set_2 # chỉ thuộc set_1

print(new_set)