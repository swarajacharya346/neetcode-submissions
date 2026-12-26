class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        s={}
        for i in nums:
            if i not in s:
                s[i]=0
            s[i]+=1
            
        return sorted(s, key=s.get, reverse=True)[:k]