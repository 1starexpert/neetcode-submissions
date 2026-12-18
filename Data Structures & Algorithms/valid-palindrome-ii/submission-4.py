class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1

        if s == s[::-1]:
            return True

        for letter in s:
            s2 = s.replace(letter, '')
            if s2 == s2[::-1]:
                return True
        return False
            