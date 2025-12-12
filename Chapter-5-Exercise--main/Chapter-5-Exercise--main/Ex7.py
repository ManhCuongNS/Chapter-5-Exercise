import numpy as np
a= np.array([[1,2],[3,4],[5,6]]) #Khởi tạo mảng NumPy 2 chiều (ndarray) có kích thước 3 hàng x 2 cột (3x2).
bool_idx = (a>2) #Thực hiện so sánh phần tử theo phần tử. Tạo ra một mảng Boolean cùng kích thước, nơi True nếu phần tử tương ứng trong a lớn hơn 2, ngược lại là False.
print(bool_idx)#In ra mảng boolean vừa tạo.
print(a[bool_idx])#Lập chỉ mục mảng: Trích xuất tất cả các phần tử từ a có vị trí tương ứng là True trong bool_idx. [3 4 5 6]

print(a[a>2])#[3 4 5 6]