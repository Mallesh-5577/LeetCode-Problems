class Solution(object):
    def firstUniqChar(self, s):
        d = {}

        for key in s:
            if key not in d:
                d[key] = 1
            else:
                d[key]+=1
            
        for i in range(len(s)):
            if d[s[i]]==1:
                return i
                break
        else:
            return -1