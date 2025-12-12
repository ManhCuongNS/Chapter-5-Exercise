import numpy as np
x = np.array([[1,2],[3,4]]) #Khởi tạo mảng x (2x2).
print(np.sum(x)) #Tính tổng của tất cả các phần tử trong mảng x.  1 + 2 + 3 + 4 = 10
print(np.sum(x, axis=0)) #Tính tổng theo trục 0 (hàng). Kết quả là tổng của các cột.Kết quả là tổng của các cột.Cột 1: 1 + 3 = 4  Cột 2: 2 + 4 = 6  [4 6]
print(np.sum(x, axis=1)) #Tính tổng theo trục 1 (cột). Kết quả là tổng của các hàng.Hàng 1: 1 + 2 = 3  Hàng 2: 3 + 4 = 7      [3 7]
x = np.array([[1,2], [3,4]])#Khởi tạo mảng x (2x2) ban đầu.
print(x) #In ra mảng x. [[1 2][3 4]]
print(x.T) #Chuyển vị ma trận x. Hàng trở thành cột, cột trở thành hàng.   [[1 3][2 4]]
v = np.array([1,2,3]) #	Khởi tạo vector 1 chiều v (shape: (3,)).
print(v) #In ra vector v.
print(v.T) #Chuyển vị vector 1 chiều v. Trong NumPy, chuyển vị của mảng 1 chiều không thay đổi hình dạng của nó.[1 2 3]