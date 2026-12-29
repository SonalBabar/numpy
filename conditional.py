import numpy as np
arr=np.array([10,20,457,676,334,543,67,443,564,789,665,564,667])
# b=arr>400
# print(b)     
# O/p
# [False False  True  True False  True False  True  True  True  True  True True]                    
#it gives boolean answer as true and false
# result=arr[arr>400]
# print(result)                    #it gives values of array
#O/p
#[457 676 543 443 564 789 665 564 667]

# result=arr[(arr>400) & (arr<700)]
# print(result)
#O/p
#[457 676 543 443 564 665 564 667]

# result=arr[(arr>400) | (arr<700)]
# print(result)
#O/p
#[ 10  20 457 676 334 543  67 443 564 789 665 564 667]

# a=np.array([1,2,3,4])
# b=np.array([5,6,7,8])
# print(np.vstack((a,b)))
# O/p
# [[1 2 3 4]
#  [5 6 7 8]]
#print(np.hstack((a,b)))
#O/p
# [1 2 3 4 5 6 7 8]


