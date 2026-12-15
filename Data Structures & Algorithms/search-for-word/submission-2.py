class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        vis = set()
        def dfs(curr_idx, i, j):
            if curr_idx==len(word):
                return True
            if i==m or j==n or i<0 or j<0:
                return False
            if (i, j) in vis:
                return False
            if board[i][j]!=word[curr_idx]:
                return False
            vis.add((i, j))
            ans = dfs(curr_idx+1, i+1, j) or dfs(curr_idx+1, i-1, j) or dfs(curr_idx+1, i, j+1) or dfs(curr_idx+1, i, j-1)
            vis.remove((i, j))
            return ans

        for i in range(m):
            for j in range(n):
                if board[i][j]==word[0]:
                    if dfs(0, i, j):
                        return True
        return False