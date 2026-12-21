class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        l=0
        for i in s:
            if i-1 not in s:
                count=1
            else :
                count=0
            while i+count in s:
                count+=1
            l=max(l,count)
        return l