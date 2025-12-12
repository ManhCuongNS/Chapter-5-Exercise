import numpy as np
a = np.array([[1,2,3,4], [5,6,7,8], [9,10,11,12]]) #...
row_r1 = a[1, :] #Truy cập hàng index 1 bằng cách sử dụng chỉ số đơn (1).
row_r2 = a[1:2, :] # Truy cập hàng index 1 bằng cách sử dụng cắt lát (1:2).
print(row_r1, row_r1.shape) #In ra row_r1 và hình dạng của nó. [5 6 7 8] (4,)
print(row_r2, row_r2.shape) # In ra row_r2 và hình dạng của nó.	[[5 6 7 8]] (1, 4)
col_r1 = a[:, 1] # Truy cập cột index 1 bằng cách sử dụng chỉ số đơn (1).
col_r2 = a[:, 1:2] #Truy cập cột index 1 bằng cách sử dụng cắt lát (1:2).
print(col_r1, col_r1.shape) #In ra col_r1 và hình dạng của nó.	[ 2 6 10] (3,)
print(col_r2, col_r2.shape) #In ra col_r2 và hình dạng của nó.[[ 2][ 6][10]] (3, 1)