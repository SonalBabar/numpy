# import numpy as np
# arr=np.array([10,20,457,676,334,543,67,443,564,789,665,564,667])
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

# import numpy as np
# arr=np.array([20,30,40,50])
# b=np.where((arr>35),"Pass","Fail")
# print(b)
#O/p
#['Fail' 'Fail' 'Pass' 'Pass']

# import numpy as np
# np.random.seed(120)
# arr=np.random.randint(1,20,6).reshape(2,3)
# print(arr)
# O/p
# [[ 8  1 11]
#  [16 18 13]]



#sort,unique,concatenate,split,ravel
#Sort
# arr=np.array([[73,44,32,45],
            # [69,45,33,21]])
# a=np.sort(arr,axis=0)
# b=np.sort(arr,axis=1)
# c=np.sort(arr,axis=None)
# print(a)
# print(b)
# print(c)
#O/p
#[[69 44 32 21]
# [73 45 33 45]]
# [[32 44 45 73]
#  [21 33 45 69]]
# [21 32 33 44 45 45 69 73]

#Unique
# arr=np.array([1,2,3,4,2,3,4])
# print(np.unique(arr))
# O/p
# [1 2 3 4]

#Concatenate
# a=np.array([1,2,3,4])
# b=np.array([5,6,7,8])
# result=np.concatenate((a,b))
# print(result)
#O/p
#[1 2 3 4 5 6 7 8]

# arr=np.array([[1,2],
#              [3,4]])
# arr1=np.array([[4,5]])
# result=np.concatenate((arr,arr1),axis=0)
# print(result)
#O/p
# [[1 2]
#  [3 4]
#  [4 5]]

# a=np.array([[1,2],[3,4]])
# b=np.array([[5],[6]])
# print(np.concatenate((a,b),axis=1))
#O/p
# [[1 2 5]
#  [3 4 6]]

#Split
# import numpy as np
# arr=np.array([1,2,3,4,5,6,7,8])
# print(np.split(arr,4))
#O/p
# [array([1, 2]), array([3, 4]), array([5, 6]), array([7, 8])]


# import numpy as np
#a=np.random.rand()         #random no between 0 and 1
#a=np.random.rand(5)        #1d array with length 5 random no. between 0 and 1
#a=np.random.rand(2,3)      #2d array with 2 rows and 3 colmns
# a=np.random.randint(10)   #provides random integer between 0 to 9
# a=np.random.randint(1,10,2)   #provide 2 random integers between 0 to 9 
# a=np.random.randint(1,10,size=(2,4))   #2d array with random values betn 0 to 9
# print(a)




