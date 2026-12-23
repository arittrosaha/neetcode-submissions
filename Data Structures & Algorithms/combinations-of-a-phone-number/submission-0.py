class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digitMap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        def dfs(digits):
            if len(digits) == 1:
                return [char for char in digitMap[digits]]
            
            combinations = dfs(digits[1:])
            currDigit = digits[0]
            currChars = digitMap[currDigit]
            newCombinations = []
            for i in range(len(combinations)):
                for char in currChars:
                    currComb = combinations[i]
                    newCombinations.append(char+currComb)
            return newCombinations
        return dfs(digits) if len(digits) else []
            