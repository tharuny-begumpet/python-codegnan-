#sum of all elements in the list
list1=[1,2,3,4,5,678]
#print(sum(list1))
sum=0
for i in list1:
    sum+=i
print(sum)

#largest element
maxx=list1[0]
for i in list1:
    if maxx<i:
        maxx=i
print(maxx)

#smallest element
minn=list1[0]
for i in list1:
    if minn>i:
        minn=i
print(minn)

#count even and odd numbers
numbers=[67,89,45,3,33,66,78,43,42]
even_count=0
odd_count=0
for i in numbers:
    if i%2==0:
        even_count+=1
    else:
        odd_count+=1
print(even_count)
print(odd_count)

#reverse a list
list2 = [9, 5, 6, 4, 3]
l = 0
r = len(list2) - 1
while l < r:
    list2[l], list2[r] = list2[r], list2[l]
    l += 1
    r -= 1
print(list2)

#second largest element in the list 
list1 = [45, 80, 60, 95, 70]
if list1[0] > list1[1]:
    largest = list1[0]
    second = list1[1]
else:
    largest = list1[1]
    second = list1[0]
for i in range(2, len(list1)):
    if list1[i] > largest:
        second = largest
        largest = list1[i]
    elif list1[i] > second:
        second = list1[i]
print("Largest =", largest)
print("Second Largest =", second)

#7.Count positive,negative,zero
list2=[12,43,0,0,-67,-45,-53]
positive_count=0
negative_count=0
zero_count=0
for i in list2:
    if(i>0):
        positive_count+=1
    elif(i<0):
        negative_count+=1
    else:
        zero_count+=1
print(positive_count)
print(negative_count)
print(zero_count)

#8.remove duplicates while maintaning the order
list3=[1,2,3,4,5,6,7,8,9,1,2,3,4]
result=[]
for i in list3:
    if i not in result:
        result.append(i)
print(result)

#9print duplicates 
list4=[1,1,2,3,4,4,6,6,7,8,5,56]
for i in range(len(list4)):
    for j in range(i+1,len(list4)):
        if list4[i]==list4[j]:
            print(list4[i])

#10 Rotate the list one position left
list5 = [10, 20, 30, 40, 50]
first = list5[0]
for i in range(len(list5) - 1):
    list5[i] = list5[i + 1]
list5[len(list5) - 1] = first
print(list5)

#count vowels and consonents in a string
string1="tharuny"
vowels="a,e,i,o,u,A,E,I,O,U"
vowels_count=0
consonents_count=0
for i in string1:
    if i in vowels:
        vowels_count+=1    
    else:
        consonents_count+=1
print(vowels_count)
print(consonents_count)

string2 = "python"
reverse = ""
for ch in string2:
    reverse = ch + reverse
print(reverse)

#check palindrome
string3="susham"
reverse=""
for ch in string3:
    reverse=ch+reverse
if reverse==string3:
    print("palindrom")
else:
    print("not a palindrom")

#count the frequency of letters in the string
string11 = "banana"
dict1 = {}
for i in string11:
    if i in dict1:
        dict1[i] += 1
    else:
        dict1[i] = 1
print(dict1)

#another approach
from collections import Counter
string_12="banana"
frequency=Counter(string_12)
print(frequency)

#Remove duplicates from a string while maintaining the order
string1 = "programming"
result = ""
for ch in string1:
    if ch not in result:
        result += ch
print(result)

#16.find first non-repeating character
string2 = "swiss"
for ch in string2:
    if string2.count(ch) == 1:
        print(ch)
        break
else:
    print("No non-repeating character found")

#17.find first repeating character
string3 = "swiss"
for ch in string3:
    if string3.count(ch)==1:
        continue
    else:
        print(ch)
        break

#18.count words in a sentence.
sentence="this is python programming"
words=sentence.split()
print(len(words))

#19.find the longest word in a sentence
sen1="welcome to python programming"
words=sen1.split()
longest="welcome"
for ch in words:
    if len(ch)>len(longest):
        longest=ch
print(longest)


string4="PyThOn PrOgrAmming"
print(string4.swapcase())

#21character frequency using dictionary
s="pavithra"
frequency={}
for ch in s:
    if ch in frequency:
        frequency[ch]+=1
    else:
        frequency[ch]=1
print(frequency)
print(max(frequency.values()))
#22most frequent character
print(max(frequency,key=frequency.get))

#23.merging two dictinaries
dict1={"a":1,"b":2,"c":3}
dict2={"d":4,"e":5,"f":6}
dict1.update(dict2)
print(dict1)

#24.find common keys
dict3={"a":1,"b":2,"c":3}
dict4={"b":4,"c":5,"d":6}
common_keys=set(dict3.keys()) &set(dict4.keys())
print(common_keys)

#25.find key with maximum value
max_key=max(dict1,key=dict1.get)
print(max_key)

#26.count the frequency of numbers in a list
l=[1,1,2,3,4,4,5,6,6,6,7,8,8,9]
count={}
for i in l:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1
print(count)

#27.find the common elements using sets















    

