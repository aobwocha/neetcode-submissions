class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        min_k = max(piles)

        while l <= r:
            m = (r + l) // 2
            cur_h = 0
            for p in piles:
                cur_h += math.ceil(p / m)

            if cur_h > h:
                l = m + 1
            else:
                min_k = m
                r = m - 1
        
        return min_k