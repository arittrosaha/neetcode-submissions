class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countHashS = {char:0 for char in s}
        countHashT = {char:0 for char in t}

        for char in s:
            countHashS[char] += 1
        
        for char in t:
            countHashT[char] += 1

        return countHashS.items() == countHashT.items()
