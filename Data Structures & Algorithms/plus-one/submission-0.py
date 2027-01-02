class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        stringify = ""
        for digit in digits:
            stringify += str(digit)
        
        intify = int(stringify)+1
        stringify = str(intify)
        return [int(char) for char in stringify]