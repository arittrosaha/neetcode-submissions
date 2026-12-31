class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def backtracking(path: str, o: int, c: int) -> None:
            if c > o or o > n:
                return
            
            if len(path) == 2*n and c == o:
                res.append(path)
                return

            backtracking(path + "(", o+1, c)
            backtracking(path + ")", o, c+1)
        backtracking("", 0, 0)
        return res
