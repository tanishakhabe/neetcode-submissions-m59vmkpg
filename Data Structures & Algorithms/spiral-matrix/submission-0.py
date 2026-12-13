class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # initialize res list 
        res = []

        # initialize boundaries 
        left, right = 0, len(matrix[0])
        top, bottom = 0, len(matrix)
        # right and bottom are out of bounds!!

        while left < right and top < bottom: 
            # get elements of top row
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1 

            # get elements of right column 
            for i in range(top, bottom):
                res.append(matrix[i][right-1])
            right -= 1
            
            if not (left < right and top < bottom): break

            # get elements of bottom row
            for i in range(right - 1, left - 1, -1):
                res.append(matrix[bottom - 1][i]) 
            bottom -= 1

            # get elements of left column
            for i in range(bottom - 1, top - 1, -1):
                res.append(matrix[i][left])
            left += 1
        return res


        