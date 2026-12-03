
def isPalindrome(s):
    a =''
    for i in s :
        if i.isalnum():
            i=i.lower()
            a+=i
    s=a
    l = 0
    r = len(s)-1
    s = list(s)
    while l<r:
     if s[l] == s[r]:
        l+=1
        r-=1
     else:
        return "not a Palindrome"
    return "palindrome"
       
print(isPalindrome(s= " "))