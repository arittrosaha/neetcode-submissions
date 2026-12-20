class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        result = []

        L = 0
        R = len(numbers)-1

        while L < R:
            if numbers[L] + numbers[R] == target:
                result.append(L+1)
                result.append(R+1)
                return result
            elif numbers[L] + numbers[R] < target:
                L += 1
            else:
                R -= 1