class Solution:
    def fib(self, n: int) -> int:
        # a = 0
        # b = 1
        # for i in range(n):
        #     a, b = b, a + b
        # return a
        if n<=1:
            return n
        return self.fib(n-1)+self.fib(n-2)