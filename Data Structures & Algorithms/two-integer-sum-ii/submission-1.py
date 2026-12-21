class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        j=1
        for i in range(len(numbers)-1):
            while(j<len(numbers)):
                if numbers[i]<target:
                    if(numbers[i]+numbers[i+j])==target:
                        return [i+1,j+1]
                j+=1


