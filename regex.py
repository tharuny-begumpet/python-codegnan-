#regex:regular expression
#--special type if characters to form searching patterns
'''META characters:
                    "." --one character
                    "?" --Zero or one character
                    "+" --one or more characters
                    "*" --zero or more characters
                    "\d" --digit   0-9
                    "\w" --any character 'a',-
                    "\s" --space
                    "{n} --length ->{5}
                    "[a-z] --sequence  -any one character
                    "[0-9] --
                    "^" --startswith
                    "$" --endswith  \w+$'''
#r- raw string

import re
text="python programming conduct3ing in no 1"
print(re.match("programming",text))  #match- Checks if the pattern matches at the beginning of the string.
print(re.search("programming",text)) #search-Searches the entire string and returns the first match.
print(re.findall("python",text))     #findall-Returns all matches as a list.
text1="student"
print(re.fullmatch("student",text1)) #fullmatch-checks whether the entire string matches the given regular expression.
print(re.sub("python","java",text))  #sub-Replaces matched text.

#validate mobile number
ph='+91 6768789876'
pattern=r'\+91 [6-9]\d{9}'
if re.fullmatch(pattern,ph):
    print('valid mobile number')
else:
    print("invalid phone number")



#email validation
import re
email='tharuny78@gmail.com'
pattern1=r'\w+\.?\w+@\w+\.\w+' # \w-characters ,+- one or more characters , \. - for dot, ?-zero ore more characters(may exsist or may not)
if re.fullmatch(pattern1,email):
    print("valid email")
else:
    print("invalid email")

#remove spaces
import re
sentance="python        is  in  room number     1"
m=re.sub(r"\s+",' ',sentance)
print(m)

#extarct all numbers from a sentance
import re
s="python 3,hi students,32,you can contact me on 7898789898"
patterns=r'\d'
print(re.findall(patterns,s))

#find all words starting with capital letters
#remove all digits from sting
#check whether a username contains only letters and numbers  [A-za-z0-9]
#extract all the emails from the text
#---t="user 1 mail isa abc@gmail.com
#       user2 mail is user2@gamil.com
#       and CEO mail is CEO@gmail.com"
#replace vowel with start[aeiouAEIOU]
#check whether a string ends with .com

#find all words starting with capital letters
import re
sentance1="Python is a Programming Language.I am Currently learning python"
pattern2=r'[A-Z]'
print(re.findall(pattern2,sentance1))

#remove all digits from string
import re
string1="codegnan PFS71,room number 1"
print(re.sub(r'\d','',string1))

#extract all the emails from the text
#---t="user 1 mail is abc@gmail.com
#       user2 mail is user2@gamil.com
#       and CEO mail is CEO@gmail.com"
import re
t="user 1 mail is abc@gmail.com user2 mail is user2@gamil.com and CEO mail is CEO@gmail.com"
pattern3=r'\w+@\w+\.\w+'
print(re.findall(pattern3,t))

import re
string2="pythonprOgrAmming"
pattern4=r'[AEIOUaeiou]'
print(re.sub(pattern4,'*',string2))

#check whether a string ends with .com
website="google.com"
pattern5=r'\w+\.\w+$'
if re.search(pattern5,website):
    print("yes")
else:
    print("no")

