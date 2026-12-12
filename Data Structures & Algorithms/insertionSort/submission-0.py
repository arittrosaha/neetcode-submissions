import copy
# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        
        every_state = []
        for i in range (len(pairs)):
            
            j = i-1
            while j >= 0 and pairs[j].key > pairs[j+1].key:
                state_changed = True
                tmp = pairs[j]
                pairs[j] = pairs[j+1]
                pairs[j+1] = tmp
                
                j -= 1
            
            every_state.append(copy.deepcopy(pairs))
        return every_state