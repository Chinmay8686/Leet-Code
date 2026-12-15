class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        while x != 0:
            digit = x % 10
            x //= 10

            # For negative numbers, max magnitude is 2147483648 (last digit 8)
            limit_digit = 8 if sign == -1 else 7
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > limit_digit):
                return 0

            rev = rev * 10 + digit

        return sign * rev