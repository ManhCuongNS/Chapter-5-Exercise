import numpy as np
a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) #Khai báo mảng 3x3
print(a) # [[1 2 3]
#  [4 5 6]
#  [7 8 9]]
b = np.array([0,2,0,1]) #tạo một mảng NumPy 1 chiều gồm 4 số
print (a[np.arange(4),b]) #
a[np.arange(4),b)] +=10
print(a)