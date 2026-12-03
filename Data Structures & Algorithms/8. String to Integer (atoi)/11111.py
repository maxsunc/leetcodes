class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        sign = 1
        minVal = -2147483648
        maxVal = 2147483647
        # whiteSpace
        while i < len(s) and s[i] == " ":
            i += 1
        if len(s) == i:
            return 0
        # we get a sign here
        if s[i] == "+":
            sign = 1
            i += 1
        elif s[i] == "-":
            sign = -1
            i += 1
        stack = []
        while i < len(s) and s[i].isnumeric():
            stack.append(ord(s[i]) - ord('0'))
            i += 1
        
        # build it
        # print(stack)
        # print(sign)
        res = 0
        multiplier = 1
        for i in range(len(stack) - 1,-1, -1):
            res += multiplier * stack[i]
            multiplier *= 10
        # print(res)
        return max(minVal, min(res * sign, maxVal))