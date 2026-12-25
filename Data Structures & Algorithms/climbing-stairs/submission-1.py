class Solution:
    def climbStairs(self, n: int) -> int:
        
        dp_arr = [None] * (n + 1)

        def recurse(n):
            if n == 0:
                return 1
            if n < 0:
                return 0
            if dp_arr[n]:
                return dp_arr[n]

            dp_arr[n] = recurse(n - 1) + recurse(n - 2)
            return dp_arr[n]
        
        return recurse(n)
