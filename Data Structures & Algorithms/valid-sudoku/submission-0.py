class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check every row column and box for 1-9
        # have a set for every box, row and column 

        row_tracker = [set() for _ in range(9)]
        col_tracker = [set() for _ in range(9)]
        box_tracker = [set() for _ in range(9)]

        # traverse through the grid 
        for r in range(9): 
            for c in range(9): 
                # skip over the "." blanks 
                cell = board[r][c]
                if cell  == ".": 
                    continue

                # box index 
                box_idx = (r // 3) * 3 + (c // 3)

                if(cell in row_tracker[r] or 
                   cell in col_tracker[c] or
                   cell in box_tracker[box_idx]
                ): 
                    return False

                row_tracker[r].add(cell)
                col_tracker[c].add(cell)
                box_tracker[box_idx].add(cell)


        return True 
                
                
                
