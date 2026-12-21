class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area=0
        for i in range(len(heights)):
            for j in range(len(heights)-1,-1,-1):
                curr=((min(heights[i],heights[j])))*(j-i)
                max_area=max(curr,max_area)
        return max_area