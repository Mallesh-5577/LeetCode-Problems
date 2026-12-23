class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        n = len(nums)
        l = 0
        temp = 0
        ans = float("-inf")
        for r in range(n):
            temp+=nums[r]
            if (r-l==k):
                temp-=nums[l]
                l+=1
            
            if (r-l+1==k):
                ans = max(ans, temp/float(k))
        
        return ans