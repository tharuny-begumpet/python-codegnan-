'''numpy--library to perform mathematical operations,matric operations
    function:block of code 
    module:file that contains many functions and variables
    package:folder that contains many modules and functions
    library:many folders that contains many packages and modules and functions'''

#numpy:numerical python

'''import numpy as np
n=np.array([1,2,3])
print(n)

import numpy as np
arr2=np.array([[1,2,3],[4,5,6]])
print(arr2)
print(type(arr2))

#array operations

arr1=np.array([10,20,30])
arr=np.array([1,2,3])
print(arr1+arr)

print(np.zeros(5))
print(np.ones(3))
print(np.size(arr1))
print(np.size(arr2))
#built-in functions
print(sum(arr1))
print(min(arr1))
print(max(arr1))
print(np.mean(arr1))
print(np.median(arr1))


print(np.size(arr2))
print(np.ndim(arr2))
print(np.shape(arr2))


lst1=[10,20,4.7,"code"]
lst2=[1,2]
print(lst1+lst2)

arr3=np.array([10,20,30,40,50])
print(arr3+5)
print(arr3*5)

#indexing
arr4=np.array([10,20,30,40,50])
print(arr4[0])
print(arr4[1:4])
print(arr4[::-1])
print(arr4[-5:-2:+1])
print(arr4[-1:-6:-1])

arr1=np.arange(1,10)
print(arr1)
new_arr=arr1.reshape(3,3)
print(np.ndim(new_arr))
print()
print(new_arr)'''


#create a 3*3 matrix and calculate the sum of each row
import numpy as np
arr5=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(np.sum(arr5,axis=1))

#find max and min without using max() and min()
import numpy as np
values=1,2,3,45,-90,89,0,-17
arr6=np.array(values)
max1=arr6[0]
min1=arr6[0]
for i in range(len(arr6)):
    if arr6[i]>max1:
        max1=arr6[i]
    if arr6[i]<min1:
        min1=arr6[i]
print(max1)
print(min1)

#replace all negative numbers with zero
import numpy as np
arr7=np.array([1,2,3,4,-9,-7,-98])
for i in range(len(arr7)):
    if arr7[i]<0:
        arr7[i]=0
print(arr7)
    
#convert one dimensional arr into two dimensional array
import numpy as np
arr1 = np.arange(1, 5)
arr2 = arr1.reshape(2, 2)
print(arr2)

#find all marks greater than 50
import numpy as np
values = 35, 60, 45, 85, 90, 25, 55
l = []
arr = np.array(values)
for i in range(len(arr)):
    if arr[i] > 50:
        l.append(int(arr[i]))
print(l)





