
###### Interview Questions  ---- Start
#Q1: swap two numbers without 3rd
'''
a=10
b=30

b,a = a,b
print("a : ",a)
print("b : ",b)

#(OR)

a=10
b=30
b=a+b
a=b-a
b=b-a

print("a : ",a)
print("b : ",b)
'''

##Q2: CGI --> count india word in this string
# IloveIndia.Indiaisbest.India/Ind.India
'''
import re

# Input string
input_string = "IloveIndia.Indiaisbest.India/Ind.India"

# Using regular expression to count occurrences of 'India' (case-sensitive)
india_count = len(re.findall(r'India', input_string))

print('India word count:',india_count) #4
'''

'''
# Input string
input_string = "IloveIndia.Indiaisbest.India/Ind.India"

# Count occurrences of 'India' directly using str.count()
india_count = input_string.count("India")

print(india_count)
'''

'''
# Input string
input_string = "IloveIndia.Indiaisbest.India/Ind.India"

# Split by a period and check occurrences of 'India'
parts = input_string.split(".")
india_count = sum(1 for part in parts if "India" in part)

print(india_count)

'''

'''
import re

# Input string
input_string = "IloveIndia.Indiaisbest.India/Ind.India"

# Find all occurrences and their positions
matches = list(re.finditer(r'India', input_string))

print(matches)
india_count = len(matches)
print(india_count)

'''

'''
# Input string
input_string = "IloveIndia.Indiaisbest.India/Ind.India"
target = "India"
target_len = len(target)

# Initialize the count
india_count = 0

# Loop through the string, slice at each position, and check
for i in range(len(input_string) - target_len + 1):
    if input_string[i:i + target_len] == target:
        india_count += 1

print(india_count)

'''



##Q3:count each letter in the string
# count each character in a string

####  Using collections.Counter
''''
from collections import Counter

s = "Bangalore 1231"
count = Counter(s)

print(count)
'''


'''
str ="Bangalore 1231"

char_count ={}

for char in str:
    print("char-->",char)
    print("char count-->",str.count(char, 0))
    char_count[char] =str.count(char,0)+0

print(char_count)

'''

'''
s = "Bangalore 1231"
char_count = {}

for ch in s:
    char_count[ch] = char_count.get(ch, 0) + 1
print(char_count)

for ch in s:
    if char_count[ch] == 1:
        print(ch)
        break

'''

''''
s = "Bangalore 1231"
char_count = {}

for ch in s:
    if ch in char_count:        # check if the character already exists
        char_count[ch] += 1     # if yes, increase count by 1
    else:
        char_count[ch] = 1      # if no, initialize with 1

print(char_count)

'''

##Q4:Count only letters (ignore spaces & digits)

'''
s = "Bangalore 1231"
char_count = {}

for ch in s:
    if ch.isalpha():  # ✅ counts only alphabetic characters (A–Z, a–z)
        char_count[ch] = char_count.get(ch, 0) + 1

print(char_count)
'''
'''
s = "Bangalore 1231"
char_count = {}

for ch in s:
    if ch.isalpha():  # ✅ check if character is a letter (A–Z or a–z)
        if ch in char_count:
            char_count[ch] += 1
        else:
            char_count[ch] = 1

print(char_count)
'''

##Q5: Count letters and digits (ignore spaces only)

'''
s = "Bangalore 1231"
char_count = {}

for ch in s:
    if ch != ' ':  # ✅ ignore spaces only
        char_count[ch] = char_count.get(ch, 0) + 1

print(char_count)

'''



##Q6:Count Letters Case-Insensitive (treat ‘B’ and ‘b’ as same)
'''
s = "BangAlore 1231"
char_count = {}

for ch in s.lower():  # ✅ convert all to lowercase
    if ch.isalpha():
        if ch in char_count:
            char_count[ch] += 1
        else:
            char_count[ch] = 1

print(char_count)
'''

##Q7:Count only digits (ignore letters & spaces)
'''
s = "Bangalore 1231"
char_count = {}

for ch in s:
    if ch.isdigit():  # ✅ counts only digits (0–9)
        char_count[ch] = char_count.get(ch, 0) + 1

print(char_count)
'''

##Q8:If You Want to Ignore Only Spaces (but Count Digits Too)
'''
s = "Bangalore 1231"
char_count = {}

for ch in s:
    if ch != ' ':  # ✅ skip space only
        if ch in char_count:
            char_count[ch] += 1
        else:
            char_count[ch] = 1

print(char_count)





##Q9:Find First non repeated character from a string
def first_non_repeated_char(s):
    for ch in s:
        if ch != ' ' and s.count(ch) == 1:   # ignores spaces
            return ch
    return None

print(first_non_repeated_char("BangalorebB 1231"))

##Q10:Reverse the sting
# Print string in reverse order using for loop

name = "ETL QA Labs"
length = len(name)
list_rev =[]
for char in range(length-1,-1,-1):
    #print(name[char])
    list_rev += name[char]
    #print(list_rev)

print("".join(list_rev))


# Print string in reverse order using while loop
name = "ETL QA Labs"
length = len(name)

start_idx=length-1
rev_str=[]
while start_idx  >= 0:
    #print(name[start_idx])
    rev_str += name[start_idx]
    start_idx =start_idx-1
print("".join(rev_str))

# Way 2: Print string in reverse order without loop

name = "ETL QA Labs"
length = len(name)
rev_str =""
for char in name:
    rev_str = char + rev_str
print(rev_str)

### using slicing

name = "ETL QA Labs"
rev = name[::-1]
print(rev)


##Q10:what is the output of below code

dict ={"Aman":"IT","Rakesh":"Mech","Aman":"CS"}
print(dict) #{'Aman': 'CS', 'Rakesh': 'Mech'}
dict2 ={"Aman":"IT","Rakesh":"Mech","Aman":"CS","Rakesh":"JE"}
print(dict2) #{'Aman': 'CS', 'Rakesh': 'JE'}

##Q11: Can we keep key as Non in dict? Yes

d = {None: "No value", "name": "Narasimha", 1: "One"}
print(d)
print(d[None])

#o/p:
#{None: 'No value', 'name': 'Narasimha', 1: 'One'}
#No value


##Q12 : find lower and dupper case letters in a string
str="Bangalore12"
lower=""
upper=""
others=""
for ch in str:
    #print(ord(ch))
    if ord(ch) >= 97 and ord(ch) <= 122:
        lower += ch
    elif ord(ch) >= 65 and ord(ch) <= 90:
        upper += ch
    else:
        others += ch

print("lower case letters :-",lower,"upper letters:- ", upper,"other  chars:- ", others)
#print(ord('a')) #97
#print(ord('z')) #122
#print(ord('A')) #65
#print(ord('Z')) #90
'''

##Q13 :
##Q14 :
##Q15 :
##Q16 :

###### Interview Questions  ---- End