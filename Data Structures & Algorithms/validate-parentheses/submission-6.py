class Solution:
    def isValid(self, s: str) -> bool:
        bracket = {
            "[":"]",
            "{":"}",
            "(":")",
        }

        closing = []
        for char in s:
            if char in bracket.keys():
                closing.append(bracket[char])
            if char in bracket.values():
                if not len(closing):
                    return False
                last = closing.pop()
                if char != last:
                    return False
        if len(closing):
            return False
        return True
            
