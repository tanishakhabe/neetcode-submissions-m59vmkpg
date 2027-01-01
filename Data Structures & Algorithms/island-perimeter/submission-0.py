class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        from collections import deque

        rows, cols = len(grid), len(grid[0])
        # find start cell
        start = None
        for r in range(rows): 
            for c in range(cols): 
                if grid[r][c] == 1: 
                    start = (r, c)
                    break
            if start: break 


        perimeter = 0
        visit = {start}
        queue = deque([start])

        while queue: 
            curr = queue.popleft()
            r, c = curr

            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
            for dr, dc in directions: 
                new_row, new_col = r + dr, c + dc
                if (new_row not in range(rows) or
                new_col not in range(cols) or grid[new_row][new_col] == 0): 
                    perimeter += 1
               
                elif ((new_row, new_col) not in visit and 
                new_row in range(rows) and new_col in range(cols) and
                grid[new_row][new_col] == 1): 
                    visit.add((new_row, new_col))
                    queue.append((new_row, new_col))
                
    
        return perimeter



        