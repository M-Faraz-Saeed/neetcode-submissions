class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered_s = "".join(c.lower() for c in s if c.isalnum())

        rev = filtered_s[::-1]
        
        if rev == filtered_s:
            return True
        else:
            return False

        