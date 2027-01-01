class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        window = deque() # ind, n

        l = 0
        res = []
        for r, n in enumerate(nums):
            while window and window[-1][1] < n:
                window.pop()
            window.append([r, n])
    
            if (r - l + 1) == k:

                res.append(window[0][1])
                l += 1
                if window[0][0] < l:
                    window.popleft()
        
        return res
        

        