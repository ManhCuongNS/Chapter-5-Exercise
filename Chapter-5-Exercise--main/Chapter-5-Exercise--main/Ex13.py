import numpy as np
x = np.array([[1,2,3], [4,5,6], [7,8,9], [10, 11, 12]]) #Khởi tạo ma trận x có kích thước 4x3 (4 hàng, 3 cột).
v = np.array([1, 0, 1]) # Khởi tạo vector v có kích thước (3,).
y = x + v # Phép cộng: NumPy tự động mở rộng vector v (kích thước 3) để khớp với kích thước của ma trận x (kích thước 4x3). Vector v được cộng vào từng hàng của ma trận x. Phép toán được thực hiện như sau: Hàngi(x) + [1, 0, 1]
print(y) #In ra ma trận y là kết quả của phép cộng.