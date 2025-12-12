import numpy as np

a = np.zeros((2,2)) # Tạo ra mảng 2x2 với tất cả  các phần từ được khởi tạo bằng 0 ([0,0] , [0,0])

b = np.ones((1,2)) # Tạo ra mảng 1x2 với tất cả  các phần tử được khởi tạo bằng 1 [[1.1]]

c = np.full((2,2) ,2) # Tạo ra mảng 2x2 với tất cả các phần tử được khởi tạo bằng 7 ([7.7],[7.7])

d = np.eye(2) # Tạo ra ma trận  đơn vị 2x2 , có đường chéo chính bằng 1 và các phần từ khác bằng o  ([1,0], [0.1])

ê = np.random.random((2,2)) # Tạo ra mảng 2x2 với các phần tử là ngẫu nhiên được lấy từ phân phối đều