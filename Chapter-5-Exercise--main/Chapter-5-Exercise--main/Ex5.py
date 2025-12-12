import numpy as np
a = np.array([[1,2], [3, 4], [5, 6]]) # Tạo ra 1 mảng numpy 3x2
print(a[[0, 1, 2], [0, 1, 0]]) # Chọn 3 phần tử bằng cách ghép cặp các chỉ số:[1 4 5]
print(np.array([a[0, 0], a[1, 1], a[2, 0]])) # Phương pháp thủ công để chọn các phần tử tương tự như trên.	[1 4 5]
print(a[[0, 0], [1, 1]]) #	 Chọn 2 phần tử bằng cách ghép cặp các chỉ số:[2 2]
print(np.array([a[0, 1], a[0, 1]])) #Phương pháp thủ công để chọn các phần tử tương tự như trên.[2 2]