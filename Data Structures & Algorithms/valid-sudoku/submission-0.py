class Solution:
    def checkIfRepetative(self, array: list[str]) -> bool:
        ValidIntegers = {"0","1", "2", "3", "4", "5", "6", "7", "8", "9"};
        seen = set()
        for i in array:
            if i == ".":
                continue
            if i not in ValidIntegers or i in seen:
                return False
            seen.add(i)
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if len(board) != 9:
            return False

        #check Rows
        row = 0
        while row < 9:
            if len(board[row]) != 9:
                return False
            print(board[row])    
            if not self.checkIfRepetative(board[row]):
                return False
            row += 1

        # check columns
        column = 0
        while column < 9:
            row =0
            newArray=[]
            while row < 9:
                newArray.append(board[row][column])
                row += 1
            if not self.checkIfRepetative(newArray):
                return False
            column += 1

        #check squares
        for box_row in range(0, 9, 3):
            for box_column in range(0, 9, 3):

                square = [ 
                    board[r][c] 
                    for r in range(box_row, box_row+3)
                    for c in range(box_column, box_column+3)
                ]

                if not self.checkIfRepetative(square):
                    return False

        return True            





               







        