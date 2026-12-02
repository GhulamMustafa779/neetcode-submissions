class Solution:
    def isPalindrome(self, s: str) -> bool:
        alpNumStr = ''
        for i in range(len(s)):
            if s[i].isalnum():
                alpNumStr += s[i]

        l = 0
        r = len(alpNumStr) - 1

        while l < r:
            if alpNumStr[l].lower() != alpNumStr[r].lower():
                return False
            l+=1
            r-=1
        
        return True