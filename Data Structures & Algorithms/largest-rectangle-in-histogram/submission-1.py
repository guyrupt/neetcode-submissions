class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        mono_stack = [] # [ind, height]
        res = 0
        for i, h in enumerate(heights):
            min_i = i
            while mono_stack and mono_stack[-1][1] >= h:
                prev_i, prev_h = mono_stack.pop()
                res = max(res, (i - prev_i) * prev_h)
                min_i = prev_i
            mono_stack.append([min_i, h])
        # print(mono_stack)
        
        for i, h in mono_stack:
            res = max(res, (len(heights) - i) * h)
        return res

        