# Định nghĩa: data dạng key và value
# Khởi tạo
# name_age = dict()
# name_age = {}
name_age = {"Min": 5, "Na": 6, "Bống": 10}
# Truy cập
print(name_age.get("Na123", "chưa cập nhật"))
# Thêm vào dict, update giá trị
# name_age["Bống"] = 12
# name_age["Nam"] = 30
# print(name_age)
# Duyệt qua các phần tử
# keys
# for k in name_age:
for k in name_age.keys():
    print(k)

# Values
for v in name_age.values():
    print(v)

# Keys và values
for k, v in name_age.items():
    print(k, v)