import numpy as np
x = np.array([[1,2],[3,4]]) # Khởi tạo mảng a 2x2
y = np.array([[5,6],[7,8]])  # Khởi tạo mảng y 2x2
v = np.array([9,10]) # Khởi tạo mảng v 2x2
w = np.array([11, 12]) # Khởi tạo mảng w 2x2
print(v.dot(w)) # Tính tích vô hướng (Dot product) giữa hai vector 1D, v và w.  = 219
print(np.dot(v, w)) # Tính tích vô hướng giữa hai vector 1D, v và w.     = 219
print(x.dot(v)) #Tính nhân ma trận-vector. Nhân ma trận $x$ (2x2) với vector v (2x1 sau khi broadcast), cho kết quả là một vector 1D.  = [39 67]
print(np.dot(x, v)) #Tính Nhân ma trận-vector bằng hàm np.dot(x, v).   x . v = [29, 67]
print(x.dot(y)) #Tính Nhân ma trận-ma trận giữa x (2x2) và y   (2x2).  = [[19 22]
print(np.dot(x, y)) #  Tính Nhân ma trận-ma trận bằng hàm np.dot(x, y).   x . y = [[19, 22], [43, 50]]