class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_prod = [1] * len(nums)
        right_prod = [1] * len(nums) 

        for i in range(len(nums)):
            left_prod_before = left_prod[i - 1] if i - 1 >= 0 else 1
            left_prod[i] = left_prod_before * nums[i]

        for i in range(len(nums) - 1, -1, -1):
            right_prod_before = right_prod[i + 1] if i + 1 < len(nums) else 1
            right_prod[i] = right_prod_before * nums[i]
        
        res = []
        for i in range(len(nums)):
            prod_l = left_prod[i - 1] if i - 1 >= 0 else 1
            prod_r = right_prod[i + 1] if i + 1 < len(nums) else 1
            # print(prod_l, prod_r, i)
            res.append(prod_l * prod_r)
 
        return res