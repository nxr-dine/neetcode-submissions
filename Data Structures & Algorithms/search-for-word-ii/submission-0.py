class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = {}
        for w in words:
            node = root
            for ch in w:
                node = node.setdefault(ch, {})
            node['$'] = w

        m, n = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            ch = board[r][c]
            node = parent[ch]

            word = node.pop('$', None)
            if word:
                res.append(word)

            board[r][c] = '#'
            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] in node:
                    dfs(nr, nc, node)
            board[r][c] = ch

            if not node:          # pruning
                del parent[ch]

        for r in range(m):
            for c in range(n):
                if board[r][c] in root:
                    dfs(r, c, root)

        return res