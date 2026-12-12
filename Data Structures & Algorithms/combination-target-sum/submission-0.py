class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if target == 0:
            return [[]]
            
        if not len(nums) or target < 0:
            return []
        
        current_num = nums[0]
        quotient = target // current_num
        
        combinations = []
        for times in range(0, quotient+1):
            remaining_target = target - current_num*times
            without_current_combinations = self.combinationSum(nums[1:], remaining_target)

            for combination in without_current_combinations:
                combinations.append(
                    combination + [current_num]*times
                )
        
        return combinations