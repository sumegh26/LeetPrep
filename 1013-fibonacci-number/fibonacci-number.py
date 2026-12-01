class Solution:
    def fib(self, n: int) -> int:

        a=0
        b=1
        result = 0

        for _ in range(n):
            temp = a+b
            a = b
            b = temp

        return a

            