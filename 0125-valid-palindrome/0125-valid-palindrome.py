class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s1 = ""
        for i in range(len(s)):
            if s[i].isalnum():
                s1+=s[i]
        
        rev = s1[::-1]
        if rev.lower()==s1.lower():
            return True
        else:
            return False