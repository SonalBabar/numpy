#section 1
# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,10])
# print(arr)
#O/p
#[ 1  2  3  4  5  6  7  8  9 10]

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20])
# print(arr)
#O/p
#[ 1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20]


# import numpy as np
# arr=np.array([[1,2,3],
#               [1,2,3],
#               [1,2,3]])
# print(arr)
#O/p
# [[1 2 3]
#  [1 2 3]
#  [1 2 3]]

# import numpy as np
# arr=np.zeros(5)
# print(arr)
#O/p
#[0. 0. 0. 0. 0.]

# import numpy as np
# arr=np.ones(5)
# print(arr)
#O/p
#[1. 1. 1. 1. 1.]

# import numpy as np
# arr=np.array([[1,2,3,4],
#               [1,2,3,4],
#               [1,2,3,4],
#               [1,2,3,4]])
# print(arr)
#O/p
# [[1 2 3 4]
#  [1 2 3 4]
#  [1 2 3 4]
#  [1 2 3 4]]


#section 3
# import numpy as np
# arr=np.array([1,2,3,4])
# arr1=np.array([5,6,7,8])
# print("Addtion of arr and arr1 is :",np.add(arr,arr1))
#O/p
#Addtion of arr and arr1 is : [ 6  8 10 12]

# import numpy as np
# arr=np.array([1,2,3,4])
# arr1=np.array([1,2,3,4])
# print("Substraction of arr and arr1 is :",np.subtract(arr,arr1))
#O/p
#Substraction of arr and arr1 is : [0 0 0 0]

# import numpy as np
# arr=np.array([1,2,3,4])
# arr1=np.array([1,2,3,4])
# print("Multiplication of arr and arr1 is :",np.multiply(arr,arr1))
#O/p
#Multiplication of arr and arr1 is : [ 1  4  9 16]

# import numpy as np
# arr=np.array([1,2,3,4])
# arr1=np.array([1,2,3,4])
# print("Division of arr and arr1 is :",np.divide(arr,arr1))
#O/p
#Division of arr and arr1 is : [1. 1. 1. 1.]

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8])
# print("Square of array is :",np.square(arr))
#O/p
#Square of array is : [ 1  4  9 16 25 36 49 64]

# import numpy as np
# arr=np.array([1,2,3,4,5,6])
# print("Square root of array is :",np.sqrt(arr))
#O/p
#Square root of array is : [1.         1.41421356 1.73205081 2.         2.23606798 2.44948974]

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8])
# print(np.sum(arr))
#O/p
#36

# import numpy as np
# arr=np.array([1,2,3,4,5,6])
# print(np.min(arr))
#O/p
#1

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8])
# print(np.max(arr))
#O/p
#8

# import numpy as np
# arr=np.array([1,2,3,4,5,6])
# print(np.mean(arr))
#O/p
#3.5

# import numpy as np
# arr=np.array([1,2,3,4,5,6])
# print(np.std(arr))
#O/p
#1.707825127659933

# import numpy as np
# arr=np.array([[1,2,3],
#                [1,2,3],
#                [1,2,3]])
# print(arr.shape)
# print(arr.flatten())
#O/p
#(3, 3)
# [1 2 3 1 2 3 1 2 3]

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# new=arr.reshape(3,4)
# print(new)
#O/p
#[[ 1  2  3  4]
#  [ 5  6  7  8]
#  [ 9 10 11 12]]

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,2,4,6,2,3,5,8])
# new=arr.reshape(4,4)
# print(new)
#O/p
#[[1 2 3 4]
#  [5 6 7 8]
#  [9 2 4 6]
#  [2 3 5 8]]

# import numpy as np
# arr=np.array([[1,2],
#               [3,4],
#               [5,6],
#               [7,8],
#               [9,10],
#               [1,2]])
# new=arr.reshape(3,4)
# print(new)
#O/p
#[[ 1  2  3  4]
#  [ 5  6  7  8]
#  [ 9 10  1  2]]

# import numpy as np
# arr=np.array([[1,2,3],
#               [1,2,3],
#               [1,2,3]])
# print(arr.flatten())
#O/p
#[1 2 3 1 2 3 1 2 3]

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,9,1,2,3,4,5,6,7,8,9,1,2,3,4,5,6])
# print(arr.reshape(2,3,4))
#O/p
#[[[1 2 3 4]
#   [5 6 7 8]
#   [9 1 2 3]]

#  [[4 5 6 7]
#   [8 9 1 2]
#   [3 4 5 6]]]

# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8,1,2,3,4,5,6,7,8,1,2,3,4])
# print(arr.reshape(5,4))
#O/p
#[[[1 2 3 4]
#   [5 6 7 8]
#   [9 1 2 3]]

#  [[4 5 6 7]
#   [8 9 1 2]
#   [3 4 5 6]]]

# import numpy as np
# arr=np.array([[[1,2,3,4],
#                [1,2,3,4],
#                [1,2,3,4],
#                [1,2,3,4]]])
# print(arr.reshape(2,8))
#O/p
#[[1 2 3 4 1 2 3 4]
 #[1 2 3 4 1 2 3 4]]


#section 5
# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8])
# print(arr.ndim)
#O/p
#1

# import numpy as np
# arr=np.array([[1,2,3,4],
#               [6,7,8,9],
#               [1,3,5,7]])
# print(arr.ndim)
#O/p
#2

# import numpy as np
# arr=np.array([[[1,2,3,4],
#                [5,6,7,8],
#                [2,4,6,8]]])
# print(arr.ndim)
#O/p
#3

# import numpy as np
# arr=np.array([[1,2,3,4],
#              [5,6,7,8],
#              [9,2,7,8]])
# print(arr.shape)
#O/p
#(3, 4)

# import numpy as np
# arr=np.array([[1,2,3,4,5],
#               [1,2,3,4,5],
#               [1,2,3,4,5],
#               [1,2,3,4,5],
#               [1,2,3,4,5]])
# print(arr.shape)
#O/p
# (5, 5)

# import numpy as np
# arr=np.array([1,2,3,4])
# print(np.dtype)
#O/p
#<class 'numpy.dtype'>

# import numpy as np
# arr=np.array([[1,2,3,4],
#               [5,6,7,8],
#               [2,4,6,8]])
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)
#O/p
# 2
# (3, 4)
# 12
# int64

# import numpy as np
# arr=np.array([[1,2,3],
#               [4,5,6],
#               [7,8,9]])
# print(arr)
# print(arr.ndim)
# print(arr.dtype)
# print(type(arr))
# print(arr.flatten())
# print(arr.reshape(1,9))
# print(np.sum(arr))
# print(np.min(arr))
# print(np.max(arr))
#O/p
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]
# 2
# int64
# <class 'numpy.ndarray'>
# [1 2 3 4 5 6 7 8 9]
# [[1 2 3 4 5 6 7 8 9]]
# 45
# 1
# 9

# import numpy as np
# arr=np.array([[45,65,34,67,64,55,65,66,72,56],
#               [44,54,67,65,45,33,66,76,76,65],
#               [76,65,66,55,64,53,76,71,45,65]])
# print(arr)
