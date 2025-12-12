import numpy as np
# Compute outer product of vectors
v = np.array([1,2,3]) # v has shape (3,)
w = np.array([4,5]) # w has shape (2,)
print(np.reshape(v, (3, 1)) * w) #
x = np.array([[1,2,3], [4,5,6]]) #Khởi tạo ma trận x (shape: (2, 3)).
print(x + v) #.Broadcasting theo hàng: Cộng ma trận x (2x3) với vector v (3,). Vector v được broadcast tới từng hàng của x. [[2 4 6]
print((x.T + w).T)  #Broadcasting phức hợp: 1. x.T (3x2).
#2. x.T + w: Cộng mảng 3x2 với w (2,). w được broadcast tới từng hàng của x.T.
#3 .T: Chuyển vị kết quả trở lại.
print(x + np.reshape(w, (2, 1)))#Broadcasting theo cột: np.reshape(w, (2, 1)) biến $w$ thành ma trận 2x1.  Cộng ma trận x(2x3) với mảng 2x1. Mảng 2x1 được broadcast tới từng cột của x.