class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])


        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        seen = set()

        def dfs(row, col):
            if row < 0 or row >= rows or col < 0 or col >= cols or grid[row][col] != 1 or (row, col) in seen:
                return 0

            seen.add((row, col))

            return 1 + dfs(row - 1, col) + dfs(row + 1, col) + dfs(row, col - 1) + dfs(row, col + 1)

        result = 0     

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    result = max(result, dfs(i, j))

        return result