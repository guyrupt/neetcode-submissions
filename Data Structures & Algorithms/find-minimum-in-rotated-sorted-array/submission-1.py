class Solution:
    def findMin(self, nums: List[int]) -> int:
        # nums = [3,4,5,6,1,2]
        #        [F,F,F,F,T,T]
        
        l, r = 0, len(nums)

        while l < r:
            mid = (l + r) // 2
            if nums[mid] <= nums[-1]:
                r = mid
            else:
                l = mid + 1
        
        return nums[l]