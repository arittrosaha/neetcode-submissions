class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not len(nums):
            return [[]]
        
        print(nums)
        current_ele = nums[0]
        without_ele = self.subsets(nums[1:])

        with_ele = []
        for subset in without_ele:
            with_ele.append(
                subset + [current_ele]
            )

        return without_ele + with_ele
