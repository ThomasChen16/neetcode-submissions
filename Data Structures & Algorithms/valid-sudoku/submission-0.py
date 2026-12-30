from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # set for rows
        rows = [set() for _ in range(9)]
        # set for columns
        cols = [set() for _ in range(9)]
        # map for the 9 boxes
        boxes = defaultdict(set)

        # loop through each coordinate of the board
        for r in range(9):
            for c in range(9):
                value = board[r][c]

                # Skip through empty values "."
                if value == ".":
                    continue
                
                # Check if value already in current row or column
                # Check if inside box by dividing r and c by 3 to separate to 3x3 boxes
                boxes_key = (r // 3, c // 3)
                if (value in rows[r]) or (value in cols[c]) or (value in boxes[boxes_key]):
                    return False
                
                # Check not, add to row and column and box
                rows[r].add(value)
                cols[c].add(value)
                boxes[boxes_key].add(value)

        return True