class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left_row = 0
        right_row = len(matrix)

        while left_row < right_row:
            mid_row = (left_row+right_row) // 2
            current_last_ele = matrix[mid_row][-1]

            if current_last_ele == target:
                return True
            elif target < current_last_ele:
                right_row = mid_row
            else:
                left_row = mid_row+1
        
        if left_row < len(matrix):
            target_row = matrix[left_row]
            left = 0
            right = len(matrix[0])
            while left < right:
                mid = (left+right) // 2
                current_ele = target_row[mid]
                if target == current_ele:
                    return True
                elif target < current_ele:
                    right = mid
                else:
                    left = mid+1

        return False
            