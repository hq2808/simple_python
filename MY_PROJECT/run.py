# my_list = [12, 3.5, "string", [5, 7]]
# print(my_list)
# print(type(my_list))

# Tạo list rỗng
# empty_list = []
# empty_list = list()
# print(empty_list)

# my_list = [12, 3.5, "string", [5, 7]]
# print(len(my_list))
# print(my_list[0])
# print(my_list[-1])
# print(my_list[1:])
# print(my_list[:-1])
# for x in my_list:
#     print(x)

# list_1 = [1, 4.5, 10]
# list_2 = ["anh", "em"]
# concat_list = list_1 + list_2
# print(concat_list)
# print(list_1.append(list_2))

# my_list = [1, 3, 6, 10, -5]
# my_list.append(50)
# list_1 = ["anh", "em"]
# my_list.extend(list_1)
# print(my_list)

# my_list = [1, 3, 6, 10, -5]
# # my_list.sort()
# my_list.sort(reverse=True)
# print(my_list)

# new_list = sorted(my_list)
# print(new_list)


# my_list = [1, 3, 6, 10, -5]
# print(my_list[::-1])    #
# my_list.reverse()
# print(my_list)

# my_list = [1, 3, 6, 10, -5]
# my_list.insert(0, 100)
# print(my_list)

# my_list = [1, 3, 6, 10, -5]
# # del my_list[2]
# # print(my_list)

# ind = my_list.index(100)
# print(ind)

# my_list = [1, 3, 6, 10, -5]
# ele = my_list.pop(3)
# print(ele)

# tuple
# tuple_1 = ("a",)
# print(tuple_1)
# print(type(tuple_1))

# Duyệt qua các phần tử của tuple
# tuple_2 = ("a", 3, 4, "b")
# print("length:", len(tuple_2))
# print(f"length: {len(tuple_2)}")
# for item in tuple_2:
#     print(item)
# print(tuple_2[1])

# tuple_1 = ("a", 3, 4, "b")
# tuple_2 = ("ada", 23, 14, "1b")
# new_tuple = tuple_1 + tuple_2
# print(new_tuple)

# tuple_1 = ("a",3, 4, "b")
# list_1 = list(tuple_1)
# list_1.append("hello")
# # del list_1[0]
# list_1.remove(3)
# new_tuple = tuple(list_1)
# print(f"New tuple: {new_tuple}")

# tuple_1 = ("a", 3, 4, "b", "a")
# count
# print(tuple_1.count("4"))
# print(tuple_1.index("a"))

tuple_1 = ("a", 3, 4, "b", "a")
tuple_2 = ("a", 3, 4, "b", "a")

print(f"ID of tuple 1 {id(tuple_1)}")
print(f"ID of tuple 2 {id(tuple_2)}")