class Solution:
    def longestPalindrome(self, s: str) -> str:
        self.resIdx = 0
        self.resLen = 0

        for i in range(len(s) - 1, -1, -1):
            self.helper(s, i, i)
            self.helper(s, i, i + 1)

        return s[self.resIdx : self.resIdx + self.resLen]

    def helper(self, s, l, r):
        while l > -1 and r < len(s) and s[l] == s[r]:
            if (r - l + 1) > self.resLen:
                self.resIdx = l
                self.resLen = r - l + 1
            
            l -= 1
            r += 1
        return