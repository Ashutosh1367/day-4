s=("h","e","l","l","o")
def reverseString(self,s):
    l=0
    r=len(s)-1
    while l<r:
        s[1],s[r]=s[r],s[l]
        l+=1
        r-=1
        return s
    0
