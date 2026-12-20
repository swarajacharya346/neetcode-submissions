class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        j = 0
        i = len(numbers) - 1

        while j < i:
            s = numbers[j] + numbers[i]

            if s == target:
                return [j+1, i+1]
            elif s > target:
                i -= 1
            else:
                j += 1