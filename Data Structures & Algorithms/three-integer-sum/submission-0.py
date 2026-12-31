class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()

        for i, n in enumerate(nums):
            shy = -n
            l, r = i + 1, len(nums) - 1
            while l < r:
                twoSum = nums[l] + nums[r]
              
                if twoSum > shy:
                    r -= 1
                elif twoSum < shy:
                    l += 1
                else:
                    res.add((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1
        return list(res)