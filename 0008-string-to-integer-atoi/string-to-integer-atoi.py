class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1       # 2147483647
        INT_MIN = -(2**31)        # -2147483648
        LIMIT = INT_MAX // 10     # 214748364

        n = len(s)
        i = 0

        # 1. Skip leading whitespace
        while i < n and s[i] == " ":
            i += 1

        # 2. Check optional sign
        sign = 1
        if i < n and s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1

        # 3. Read digits and clamp on overflow
        res = 0
        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")

            if res > LIMIT or (res == LIMIT and digit > 7):
                return INT_MAX if sign == 1 else INT_MIN

            res = res * 10 + digit
            i += 1

        return res * sign