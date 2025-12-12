import numpy as np
 a = np.array([1,2,3,4,5,6,7,8,9]) #Tạo mảng NumPy 1 chiều với các phần tử 1, 2, 3.

 print(type(a)) # In ra  kiểu dữ liệu của biến a  #(class)
 print(a.shape) # In ra hình dạng  / kích thước của biến a
 print(a[0],a[1].a[2]) # In ra các phần tử tại vị trí index 0,1,2 ( 1,2,3)
 a[0] =5# Thay đổi giá trị ở index 0 thành 5
 print(a)   #[5,2,3]

 b = np.array([1,2,3],[4,5,6])  # Tạo mảng Numpy 2 chiều (với 2 hàng 3 cột)
 print(b.shape) # In ra hình dạng kích thước của b (2,3)
 print(b[0,0], b[0,1], b[1,0]) # Truy cập và in ra các vị trí tại hàng 0 cột 0 (1) , hàng  0 cột 1 ( 2 ) , hàng 1 cột 0 (4)