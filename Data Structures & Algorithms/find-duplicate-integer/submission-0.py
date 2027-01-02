class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        bit_mask = 0

        for n in nums:
            mask = 1 << n
            if bit_mask & mask:
                return n
            bit_mask |= mask
        
        