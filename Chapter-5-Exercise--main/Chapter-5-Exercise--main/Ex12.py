import numpy as np
x = np.array([[1,2,3], [4,5,6], [7,8,9], [10, 11, 12]]) #Khởi tạo ma trận x có kích thước 4x3.
v = np.array([1, 0, 1])# Khởi tạo vector v có kích thước (3,).
vv = np.tile(v, (4, 1)) #Lặp lại (Tile) vector v: Tạo ma trận vv bằng cách lặp lại v 4 lần theo trục hàng (chiều thứ nhất) và 1 lần theo trục cột (chiều thứ hai). vv có kích thước 4x3.
print(vv) # In ra ma trận vv đã được tạo. [[1 0 1] [1 0 1] [1 0 1] [1 0 1]]
y = x + vv #Phép cộng Ma trận : Cộng ma trận x với ma trận vv theo từng phần tử. Phép toán này được thực hiện vì cả hai mảng đều có cùng kích thước 4x3. y có kích thước 4x3.
print(y) #In ra ma trận y sau phép cộng.	[[ 2 2 4] [ 5 5 7] [ 8 8 10] [11 11 13]]