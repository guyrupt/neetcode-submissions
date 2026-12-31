class Solution:
    def trap(self, height: List[int]) -> int:
        left_max, right_max = [0] * len(height), [0] * len(height)

        for i in range(1, len(height)):
            if height[i - 1] > left_max[i - 1]:  
                left_max[i] = height[i - 1]
            else:
                left_max[i] = left_max[i - 1]
        
        for i in range(len(height) - 2, -1, -1):
            if height[i + 1] > right_max[i + 1]:
                right_max[i] = height[i + 1]
            else:
                right_max[i] = right_max[i + 1]
        
        res = 0
        for i in range(len(height)):
            left_m, right_m = left_max[i], right_max[i]
            res += max(0, min(left_m, right_m) - height[i])
        
        return res
