nums=[10,5,6,-7,-5,2,-4,6]
#index of fisrt negavtive number

for i in range(len(nums)):
    if nums[i]<0:
        print(i)
        break
#count no of negetive and non negative integers
negetive_count=0
positive_count=0
for i in nums:
    if i<0:
        negetive_count+=1
    else:
        positive_count+=1
print(negetive_count)
print(positive_count)

#find the index of negative number from the last
for i in range(-1, -len(nums)-1, -1):
    if nums[i] < 0:
        print(i)
        break



# l1=[1,2,3,4,5,6]
# rev=[]
# for i in l1:
#     rev.insert(0,i)
# print(rev)


