class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d=dict()
        d1=dict()
        for i in s:
            if i in d.keys():
                d[i]+=1
            else:
                d[i]=0
        for j in t:
            if j in d1.keys():
                d1[j]+=1
            else:
                d1[j]=0
        return d==d1