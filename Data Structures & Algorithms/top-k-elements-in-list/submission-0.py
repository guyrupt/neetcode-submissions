class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_freq = {}
        freq_num = [[] for _ in range(len(nums))]
        # print(freq_num)

        for n in nums:
            num_freq[n] = num_freq.get(n, 0) + 1
        
        for n, freq in num_freq.items():
            freq_num[freq - 1].append(n)
        
        res = []
        for i in range(len(nums) - 1, -1, -1):
            numbers = freq_num[i]
            while k > 0 and numbers:
                res.append(numbers.pop())
                k -= 1

        return res