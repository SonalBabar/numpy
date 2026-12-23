# import numpy as np
# arr=np.array([1,2,3,4,5,6])
# print(arr)
# print(arr.shape)
# new=arr.reshape(2,3)
# print(new)
# print(new.shape)
#O/p
# [1 2 3 4 5 6]
# (6,)
# [[1 2 3]
#  [4 5 6]]
# (2, 3)
# arr=np.array([1,2,3,4,5,6,7,8])
# new=arr.reshape(2,2,2)
# print(new)
# print(new.ndim)
#O/p
# [[[1 2]
#   [3 4]]

#  [[5 6]
#   [7 8]]]
# 3

#reshape
# new=arr.reshape(4,-1)
# print(new)
# print(new.ndim)
# #O/p
# [[1 2]
#  [3 4]
#  [5 6]
#  [7 8]]
# 2

#Flatten()
# arr=np.array([[1,2,3,4],
#               [5,6,7,8]])
# new=arr.flatten()
# print(new)
#O/p
#[1 2 3 4 5 6 7 8]

#Copy
# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# copy=arr.copy()
# copy[2]=100
# arr[3]=120
# print("Copy :",copy)
# print("Original :",arr)
#O/p
# Copy : [  1   2 100   4   5   6   7   8   9  10  11  12]
# Original : [  1   2   3 120   5   6   7   8   9  10  11  12]

#View
# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# view=arr.view()
# view[2]=100
# arr[3]=120
# print("View :",view)
# print("Original :",arr)
#O/p
# View : [  1   2 100 120   5   6   7   8   9  10  11  12]
# Original : [  1   2 100 120   5   6   7   8   9  10  11  12]


