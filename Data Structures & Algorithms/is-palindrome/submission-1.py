class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2=''
        s1=''
        for char in s.lower():
            if char.isalpha() or char.isdigit():
                s2=char+s2
                s1=s1+char
        if s1==s2:
            return True
        return False




        
        