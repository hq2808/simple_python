import re

# match
# my_string = "Hello, nice to meet you"
# match = re.match("Hello", my_string)
# print(match)
# # print(match.span())
# # print(match.group())

# # search - phần tử khớp đầu tiên
# my_string = "Hello, nice to meet you meet"
# match = re.search("meet", my_string)
# print(match)
# print(match.span())
# print(match.group())

# findall - phần tử khớp đầu tiên
# my_string = "Hello, nice to meet you meet"
# match = re.findall("meet", my_string)
# print(match)

# split
my_string = "Hello, nice to meet you nice to meet you"
# match = re.split("nice", my_string)
match = re.split("nice", my_string, maxsplit=1)
print(match)

# sub
new_str = re.sub("nice", "ecin", my_string)
print(new_str)
