class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        if n == 0:
            return 1.0

        exp = abs(n)
        ans = 1.0
        base = x

        while exp > 0:
            if exp & 1:
                ans *= base
            base *= base
            exp >>= 1

        return 1.0 / ans if n < 0 else ans