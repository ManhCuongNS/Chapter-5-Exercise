import numpy as np
x = np.array([[1,2,3], [4,5,6], [7,8,9], [10, 11, 12]]) #Khởi tạo ma trận x có kích thước 4 hàng x 3 cột (4, 3).
v = np.array([1, 0, 1])#Khởi tạo vector v có kích thước (3,).
y = np.empty_like(x) # Tạo mảng y có cùng hình dạng (shape) và kiểu dữ liệu (dtype) với x. Các giá trị khởi tạo của y là ngẫu nhiên . y.shape là (4, 3)
for i in range(4): # Bắt đầu vòng lặp qua 4 hàng của ma trận x (tương ứng với i = 0, 1, 2, 3).
y[i, :] = x[i, :] + v #Phép cộng element-wise (từng phần tử): Lấy hàng thứ $i$ của x và cộng nó với toàn bộ vector v. Kết quả được gán cho hàng thứ $i$ của y. Thao tác này là Broadcasting tự động giữa mảng 1D (hàng của x) và mảng 1D (v).
print(y) #In ra ma trận y sau khi tất cả các hàng đã được tính toán.