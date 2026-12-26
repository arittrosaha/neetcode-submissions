class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            heaviest = heapq.heappop_max(stones)
            secondHeavy = 0
            if len(stones):
                secondHeavy = heapq.heappop_max(stones)
            smashedWeight = heaviest-secondHeavy
            heapq.heappush_max(stones, smashedWeight)
        return stones[0]