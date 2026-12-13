class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:

        # initialize left sum and right sum
        leftSum = 0
        rightSum = 0

        # while left and right diagonals in bounds
        left_row, left_col =  0, 0
        right_row, right_col = 0, len(mat) - 1 
        
        while (0 <= left_row <= len(mat) - 1) and (0 <= left_col <= len(mat) - 1): 
            print(mat[left_row][left_col])
            print(mat[right_row][right_col])
        
            # if left == right cell: 
                # do not update right sum
            if (left_row == right_row) and (left_col == right_col):
                leftSum += mat[left_row][left_col] 
            
            else: 
                leftSum += mat[left_row][left_col] 
                rightSum += mat[right_row][right_col]

            # move left and right pointers
            left_row += 1
            left_col += 1 
            right_row += 1 
            right_col -= 1

        # return left + right sum
        return leftSum + rightSum    
        