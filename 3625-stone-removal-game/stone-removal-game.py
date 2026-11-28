class Solution:
    def canAliceWin(self, n: int) -> bool:
        alice_win = False
        current = 10
        while n >= current:
            n -= current
            alice_win = not alice_win
            current -= 1
        return alice_win