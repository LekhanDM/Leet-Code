class Solution:
    def numEnclaves(self, grid: list[list[int]]) -> int:
        rows = len(grid)

        cols = len(grid[0])

        def dfs(r, c):

            if r < 0 or c < 0 or r >= rows or c >= cols:

                return

            if grid[r][c] == 0:

                return

            grid[r][c] = 0

            dfs(r + 1, c)

            dfs(r - 1, c)

            dfs(r, c + 1)

            dfs(r, c - 1)

        # Check first and last columns

        for r in range(rows):

            dfs(r, 0)

            dfs(r, cols - 1)

        # Check first and last rows

        for c in range(cols):

            dfs(0, c)

            dfs(rows - 1, c)

        # Count remaining land cells

        count = 0
        for r in range(rows):

            for c in range(cols):

                if grid[r][c] == 1:

                    count += 1

        return count