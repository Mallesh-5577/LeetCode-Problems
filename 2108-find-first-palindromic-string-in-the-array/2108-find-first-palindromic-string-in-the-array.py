class Solution(object):
    def firstPalindrome(self, words):

        for i in range(len(words)):
            rev = words[i][::-1]

            if rev==words[i]:
                return rev
                break
        
        return ""
