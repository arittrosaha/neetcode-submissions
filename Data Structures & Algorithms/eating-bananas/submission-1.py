from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        num_piles = len(piles)
        max_pile = max(piles)

        low_k = 1
        high_k = max_pile

        while low_k < high_k:
            mid_k = (low_k + high_k) // 2
            is_inbounds = self.is_k_inbounds(mid_k, piles, h)

            if is_inbounds:
                high_k = mid_k
            else:
                low_k = mid_k + 1
            print(low_k, high_k)
        
        return high_k
    
    def is_k_inbounds(self, current_k, piles, h):
        real_h = 0

        for pile in piles:
            real_h += ceil(pile/current_k)
        
        return real_h <= h

        # if actual_h > h:
        #     return -1
        # else:
        #     return 1
