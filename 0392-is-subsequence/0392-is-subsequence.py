class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        left = 0
        
        for right in range(len(t)):
            if left == len(s):
                break
            if left<len(s) and s[left]==t[right]:
                left+=1
        return left==len(s) 

        