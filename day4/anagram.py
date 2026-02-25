def anagram(s,y):
    if(len(s)!=len(y)):
        return False
    s1=sorted(s)
    s2=sorted(y)
    if(s1==s2):
        return True
    else:
        return False
s=input("enter the first string:")
y=input("enter the second string:")
print(anagram(s,y))
