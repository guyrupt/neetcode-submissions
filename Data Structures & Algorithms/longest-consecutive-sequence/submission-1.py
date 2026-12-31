class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        nums_set = set(nums)


        for n in nums_set:
            if n - 1 in nums_set:
                continue
            seq_l = 0
            while n in nums_set:
                seq_l += 1
                n += 1
            res = max(res, seq_l)
        
        return res