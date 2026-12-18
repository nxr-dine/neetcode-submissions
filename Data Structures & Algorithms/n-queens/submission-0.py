class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        cols, diag, anti = set(), set(), set()
        queens = [0] * n  # queens[r] = column of the queen in row r

        def backtrack(r: int) -> None:
            if r == n:
                res.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
                return
            for c in range(n):
                if c in cols or (r - c) in diag or (r + c) in anti:
                    continue
                # choose
                cols.add(c); diag.add(r - c); anti.add(r + c)
                queens[r] = c
                # explore
                backtrack(r + 1)
                # un-choose (backtrack)
                cols.remove(c); diag.remove(r - c); anti.remove(r + c)

        backtrack(0)
        return res
        