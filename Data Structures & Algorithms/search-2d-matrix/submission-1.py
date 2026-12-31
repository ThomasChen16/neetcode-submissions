class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # Loop rows
        for r in range(len(matrix)):
            low = 0
            # Get the inner length (columns)
            high = len(matrix[0]) - 1

            # Loop columns
            while low <= high:
                mid = low + (high - low) // 2

                # Compare with target
                if matrix[r][mid] == target:
                    return True
                elif matrix[r][mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
                
        
        return False

                