import re

#string = "asad fgfg dgdg 11"
string = "asad fgfg dgdg 11 @#$% 3.2 4.3"

alphabets = len(re.findall(r"[A-Za-z]", string))
digits=  len(re.findall(r"\d", string))
spaces= len(re.findall(r"\s", string))
specials  = len(re.findall(r"[^A-Za-z0-9\s]", string))
specials1  = len(re.findall(r"[^A-Za-z\d\s]", string))

print("alphabets:" , alphabets)
print("digits:",digits)
print("spaces:" ,spaces)
print("specials chars:", specials)
print("specials1 char" ,specials1)


x=len(re.findall("[A-Za-z]", string))
print ("x:",x)
