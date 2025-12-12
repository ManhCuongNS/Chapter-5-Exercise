import numpy as np
v = np.array([1,2,3]) # Tạo mảng 1 chiều v = [1, 2, 3
w = np.array([4,5]) # Tạo mảng 1 chiều w = [4, 5]
print(np.reshape(v, (3, 1)) * w) # Chuyển v từ [1,2,3] thành mảng 2 chiều 3x1: # [[1],
#  [2],
#  [3]]
x = np.array([[1,2,3], [4,5,6]]) # Tạo mảng 2 chiều x có shape (2,3)
print(x + v) #NumPy broadcast v theo hàng, cộng từng hàng của x với v [[2 4 6]
print((x.T + w).T) #Broadcasting phức hợp: Cộng $w$ vào từng cột của $x$. x.T (3x2) được cộng với w (2,) (broadcast theo hàng của x.T), sau đó chuyển vị lại.  [[ 5 6 7][ 8 10 12]]
print(x + np.reshape(w, (2, 1))) # Broadcasting theo cột: Cộng ma trận x (2x3) với mảng 2x1 (từ np.reshape(w, (2, 1))). Mảng 2x1 được broadcast tới từng cột của x.[[ 5 6 7][ 9 10 11]]
print(x * 2) #PNhân mọi phần tử trong ma trận x với giá trị là 2. [[ 2 4 6][ 8 10 12]]