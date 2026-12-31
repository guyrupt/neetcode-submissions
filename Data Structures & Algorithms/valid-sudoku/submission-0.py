class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        grids = defaultdict(set)

        for r, row in enumerate(board):
            for c, n in enumerate(row):
                if n == '.': continue
                grid_r = r // 3
                grid_c = c // 3
                # print(r, c, n, rows[r], cols[c], grids[(grid_r, grid_c)])
                if n in rows[r]: return False
                if n in cols[c]: return False
                if n in grids[(grid_r, grid_c)]: return False
                rows[r].add(n)
                cols[c].add(n)
                grids[(grid_r, grid_c)].add(n)
        return True