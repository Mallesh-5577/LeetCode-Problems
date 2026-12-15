class Solution(object):
    def xorOperation(self, n, start):
        count = 0

        for i in range(start,start+n*2,2):
            count = count^i
        
        return count