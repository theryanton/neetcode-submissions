class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        minrate = max(piles)

        while l <= r:
            k = l + (r-l) // 2
            time = 0
            for p in piles:
                time += math.ceil(p / k)

            if time <= h:
                minrate = min(minrate, k)
                r = k - 1
            else:
                l = k + 1
        
        return minrate