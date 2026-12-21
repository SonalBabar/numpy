import numpy as np
arr=np.array([1,2,3,4,5,6])
print(arr)
print(type(arr))
print(arr.dtype)

arr1=np.array([1,2,3,4,5])
arr2=np.array([5,4,3,2,1])
result=arr1+arr2
print(result)
print("total is",np.sum(arr1))
print("minimum is",np.min(arr1))
print("maximum is",np.max(arr1))
print("average is",np.average(arr1))
