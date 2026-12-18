class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_count = dict()
        max_char_count = 0
        max_substring = 0

        l = 0
        for r in range(len(s)):
            char_count[s[r]] = char_count.get(s[r], 0) + 1
            max_char_count = max(max_char_count, char_count[s[r]])

            while (r - l + 1) - max_char_count > k:
                char_count[s[l]] -= 1
                l += 1
            
            max_substring = max(max_substring, (r - l + 1))
        return max_substring