class Solution:
    def isValid(self, s: str) -> bool:
        flag=False
        i=0
        n=len(s)
        while i<len(s)/2:
            if s[i]=="(":
                if s[n-i-1]==")":
                    flag=True
                else:
                    flag=False
            if s[i]=="[":
                if s[n-i-1]=="]":
                    flag=True
                else:
                    flag=False
            if s[i]=="{":
                if s[n-i-1]=="}":
                    flag=True
                else:
                    flag=False
            i+=1
        return flag