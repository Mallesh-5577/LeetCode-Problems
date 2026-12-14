class Solution(object):
    def countDigits(self, num):

        n = num
        count = 0

        while num>0:
            digit = num%10
            if n%digit==0:
                count+=1
            
            num = num//10
        
        return count