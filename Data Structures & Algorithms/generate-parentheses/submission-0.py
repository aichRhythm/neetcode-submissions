class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans, sol = [], []

        def backtrack(openn, close):
            if len(sol) == n * 2:
                ans.append("".join(sol))
            
            if openn < n:
                sol.append('(')
                backtrack(openn + 1, close)
                sol.pop()

            if close < openn:
                sol.append(')')
                backtrack(openn, close + 1)
                sol.pop()

        backtrack(0, 0)
        return ans