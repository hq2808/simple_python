# 📝 Bài tập Python cơ bản

## **Bài 1**

Tính tiền: - Giá rau: **15.000đ/kg** - Giá thịt: **120.000đ/kg** - Bạn
mua **2kg rau** và **0.5kg thịt**

## **Bài 2**

1.  Nhập vào **Họ**, **Tên đệm** và **Tên**
2.  Nối lại thành **họ tên đầy đủ**
3.  Viết hoa toàn bộ họ tên rồi in ra màn hình

## **Bài 3**

In ra **tất cả các ký tự số** trong một chuỗi\
(gợi ý: dùng `.isdigit()`)

## **Bài 4**

Đếm số lượng **nguyên âm** xuất hiện trong câu tiếng Anh\
Nguyên âm bao gồm:\
`a, e, i, o, u`

## **Bài 5**

Đảo ngược chuỗi

## **Bài 6**

Tách **tên file** và **extension**\
Ví dụ: - `abc.txt` - `abc.d.txt`

## **Bài 7**

Kiểm tra xem **user có được vào club hay không**

## **Ghi chú về kiểu dữ liệu**

-   **list**: chứa nhiều phần tử, mutable → `[]`
-   **tuple**: giống list nhưng immutable → `()`
-   **set**: không trùng lặp phần tử → `{}`
-   **dictionary**: dạng key-value → `{ "key": "value" }`

## **Bài 8**

Tính **điểm trung bình của từng môn** trong lớp

# 🛠 Tạo môi trường ảo Python

## **Dùng venv**

``` bash
python -m venv myvenv
```

Kích hoạt môi trường (PowerShell):

``` bash
.\myvenv\Scriptsctivate
```

Nếu bị lỗi:

``` bash
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

# 🐍 Môi trường ảo bằng Miniconda

Kiểm tra:

``` bash
conda --version
```

Tạo môi trường:

``` bash
conda create --name py37 python=3.7
```

Kích hoạt:

``` bash
conda activate py37
```

Xóa môi trường:

``` bash
conda env remove --name py37
```

cài nump

``` bash
pip install numpy
```
# Liệt kê các thư viện của mình
``` bash
pip list
```

tạo ra file lưu thư viện

``` bash
pip freeze > requirements.txt
```

Cài thư viện từ file requirements.txt
``` bash
pip install -r requirements.txt
```

# Fast api
ctr shift p
``` bash
pip install fastapi
pip install uvicorn
```

crud
``` bash
pip install fastapi uvicorn sqlalchemy[asyncio] asyncpg
```
# Python error types
## **SyntaxError**
## **NameError**
## **IndexError**
## **ModuleNotFoundError**
## **AttributeError**

## **KeyError**
## **TypeError**
## **ImportError**
## **ValueError**
## **ZeroDivisionError**

# Exception handling - xử lý ngoại lệ
### try:
### except:
### else:
### finally

# Regular expression - biểu thức chính quy
## REGEX
### tìm kiếm thông tin
### Validate format(email, phone number,...)
### Thay thế đoạn text

## Module: re
### re.match()
### re.search()
### re.findall()
### re.split()
### re.sub()


# CLASS, OBJECR - Lớp, đối tượng
## Encapsulaton - tính đóng gói
### Hạn chế truy cập vào trạng thái bên trong của đối tượng
-   1_(1 dấu gạch dưới): protected
-   __(2 dấu gạch dưới): private

## Inheritance - tính kế thừa
### cho phép định nghĩa class mà kế thừa các phương thức và 

## Polymorphism - tính đa hình
### có nhiều các để triển khai 1 phương thức cùng là phương thức kêu: mèo thì meomoe, bò thì moo

## ABSTRACTION - Tính chất trừu tượng
### che giấu chi tiết phức tạp, chỉ lộ ra cái cần thiết để sử dụng

# Higher order function là nền tả để xây dựng Decorators
wrapped function(hàm được bao) \
warpper function(hàm bao)
