class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f = Counter(s)
        count = 0
        s = deque(sorted(f.values()))
        while len(s) > k:
            count += s.popleft()
        return count