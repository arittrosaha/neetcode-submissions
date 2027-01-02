class Solution:
    def findMin(self, nums: List[int]) -> int:
        def binarySearch(l:int, r:int) -> int:
            if l == r:
                return nums[l]
            
            m = (l+r)//2
            left = nums[l]
            right = nums[r]
            mid = nums[m]

            if right < mid:
                return binarySearch(m+1, r)
            else:
                return binarySearch(l, m)
        
        return binarySearch(0, len(nums)-1)
            
            
            