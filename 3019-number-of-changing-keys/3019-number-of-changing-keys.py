class Solution(object):
    def countKeyChanges(self, s):
        s1 = s.lower()
        count = 0
        for i in range(0,len(s1)-1):
            if s1[i]!=s1[i+1]:
                count+=1
        
        return count
