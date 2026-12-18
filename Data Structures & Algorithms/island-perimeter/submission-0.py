class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        
        perimeter = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                for r1, c1 in directions:

                    new_row = r + r1
                    new_col = c + c1
                    if grid[r][c] == 0:
                        continue
                    if new_row < 0 or new_row > len(grid) - 1:
                        perimeter += 1
                    elif new_col < 0 or new_col > len(grid[0]) - 1:
                        perimeter += 1
                    elif grid[new_row][new_col] == 0:
                        perimeter += 1 
        return perimeter