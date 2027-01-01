class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        def can_eat(spd):
            time = 0
            for p in piles:
                time += math.ceil(p / spd)
            return time <= h

        while l < r:
            mid = (l + r) // 2
            if can_eat(mid):
                r = mid
            else:
                l = mid + 1
        
        return l
        


    
