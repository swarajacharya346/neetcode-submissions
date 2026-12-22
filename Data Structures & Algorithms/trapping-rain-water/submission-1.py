class Solution:
    def trap(self, height: List[int]) -> int:
        i = 0
        j = len(height) - 1

        leftMax = 0
        rightMax = 0

        water = 0
        while i < j:
            if(leftMax==0 and height[i]<height[i+1]):
                i+=1
                continue
            if(rightMax==0 and height[j]<height[j-1]):
                j-=1
                continue
            if height[i] < height[j]:
                leftMax = max(leftMax, height[i])
                water += leftMax - height[i]
                i += 1
            else:
                rightMax = max(rightMax, height[j])
                water += rightMax - height[j]
                j -= 1
        return water