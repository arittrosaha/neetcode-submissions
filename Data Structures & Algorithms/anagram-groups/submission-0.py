class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strsSorted = ["".join(sorted(string)) for string in strs] # mnlogn
        hashIdxGrouping = {sortedStr:[] for sortedStr in strsSorted} # m
        for i, sortedStr in enumerate(strsSorted): # m
            hashIdxGrouping[sortedStr].append(i)
        
        return [ [strs[i] for i in idxes] for _, idxes in hashIdxGrouping.items() ]
        

