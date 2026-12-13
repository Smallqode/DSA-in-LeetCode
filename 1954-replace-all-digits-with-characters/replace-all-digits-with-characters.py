class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = []
        for i in range(1, n, 2):
            d =int(s[i])
            c = s[i - 1]
            ans.append(c)
            c = chr((((ord(c) - ord('a')) + d) % 26) + ord('a'))
            ans.append(c)
        if n % 2 == 1:
            ans.append(s[-1])
        return "".join(ans)