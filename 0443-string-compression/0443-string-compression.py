class Solution(object):
    def compress(self, chars):
        
        res =""
        count=1
        for i in range(len(chars)-1):
            if chars[i]==chars[i+1]:
                count+=1
            else:
                res+=chars[i]+(str(count) if count>1 else "")
                count=1
        res+=chars[-1]+(str(count) if count>1 else "")
        chars[:len(res)] = list(res)
        return len(res)