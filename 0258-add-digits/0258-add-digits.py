class Solution(object):
    def addDigits(self, num):
        res = 0
        while num>0:
            digit = num%10
            res = res + digit
            num = num//10
        
        while res>9:
            ans = 0
            while res>0:
                digit = res%10
                ans = ans + digit
                res = res//10
            res = ans
        return res
