##Boolean MAsking
# import numpy as np
# arr=np.array([10,20,30,40,50,60])
# b=arr>40
# filter=arr[b]
# print(filter)
# print(b)
#O/p
#[50 60]

##Broadcasting
# import numpy as np
# arr=np.array([1,2,3,4])
# b=10
# print(arr+b)
#O/p
#[11 12 13 14]
# import numpy as np
# arr=np.array([1,2,3])
# arr1=np.array([[1,2,3],
#                [1,2,3]])
#print(arr+arr1)
# print(arr1+arr)
#O/p
# [[2 4 6]
#  [2 4 6]]

# arr=np.array([30,40,50,60,70])
# arr1=np.array(["Fail","Pass"])
# result=np.where(arr>35,arr1[1],arr1[0])
# print(result)
#O/p
#['Fail' 'Pass' 'Pass' 'Pass' 'Pass']