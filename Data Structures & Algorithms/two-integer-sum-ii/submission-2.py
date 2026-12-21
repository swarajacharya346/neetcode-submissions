class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)-1, 0, -1):
            j = i - 1
            while j >= 0:
                if numbers[i] + numbers[j] == target:
                    return [j+1, i+1]
                j -= 1


