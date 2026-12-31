class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # print(help(heapq))
        
        l = 0
        # r - l + 1 = k -> r = k - 1 + l
        r = k - 1
        heap = [[-n, i] for i, n in enumerate(nums[l:r + 1])]
        heapq.heapify(heap)
        # print(heap)
        res = []
        while r < len(nums):
            heapq.heappush(heap, [-nums[r], r])
            while heap and heap[0][1] < l:
                heapq.heappop(heap)
            
            res.append(-heap[0][0])
            r += 1
            l += 1
        return res