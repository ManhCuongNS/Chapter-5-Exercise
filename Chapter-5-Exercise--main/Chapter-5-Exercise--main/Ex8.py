import numpy as np
x = np.array([1,2]) # Khởi tạo mảng x với các số nguyên.
print(x.dtype) # In ra kiểu dữ liệu của x. int64

x = np.array([1.2 , 2.0]) #Khởi tạo mảng x với các số thực (floating-point).
print(x.dtype)# In ra kiểu dữ liệu của x.	float64

x = np.array([1.2 ], dtype=np.int64) #Khởi tạo mảng x với giá trị là số thực, nhưng buộc ép kiểu thành np.int64 bằng cách sử dụng tham số dtype.
print(x.dtype) # In ra kiểu dữ liệu của x.	int64