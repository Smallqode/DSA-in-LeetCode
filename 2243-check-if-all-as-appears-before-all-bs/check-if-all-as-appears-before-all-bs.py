class Solution:
    def checkString(self, s: str) -> bool:
        b = False
        for x in s:
            if x == 'b':
                b = True
            if x == 'a':
                if b:
                    return False
        return True