class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]:
            return

        m, n = len(grid), len(grid[0])

        queue = deque()
        visited = set()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    queue.append((i, j, 0))
                    visited.add((i, j))

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        while queue:
            row, col, current_dist = queue.popleft()
            grid[row][col] = current_dist

            for dr, dc in directions:
                nr, nc = row + dr, col + dc

                if (
                    0 <= nr < m
                    and 0 <= nc < n
                    and (nr, nc) not in visited
                    and grid[nr][nc] != -1
                ):
                    visited.add((nr, nc))
                    queue.append((nr, nc, current_dist + 1))
