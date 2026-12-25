class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = set()

        for k in range(len(nums)):
            if k > 0 and nums[k] == nums[k-1]:
                continue
            j = k + 1
            i = len(nums) - 1
            
            while j < i:
                total = nums[i] + nums[j] + nums[k]

                if total == 0:
                    ans.add((nums[k], nums[j], nums[i]))
                    j += 1
                    i -= 1

                elif total > 0:
                    i -= 1

                else:
                    j += 1

        return [list(x) for x in ans]