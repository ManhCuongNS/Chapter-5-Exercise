import numpy as np
a = np.array([[1,2,3,4] , [5,6,7,8] , [9,10,11,12]]) # Tạo ra mảng 3x4

b  = a[:2 , 1:3] # Cắt lát mảng a để tạo mảng b. (b là mảng 2x2: [[2, 3], [6, 7]])

print (a[0,1]) # In ra hàng O cột 1 (2)

b[0,0 ] = 77 # Tại vị trí hàng 0 , cột 0 của mảng  thay 2 bằng 77

print(a[0,1]) #In ra giá trị của phần tử tại hàng 0, cột 1 trong mảng a sau khi thay đổi b.