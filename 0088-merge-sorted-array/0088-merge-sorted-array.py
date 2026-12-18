class Solution(object):
    def merge(self, nums1, m, nums2, n):

        nums3 = []
        for i in range(m):
            nums3.append(nums1[i])
        
        for i in range(n):
            nums3.append(nums2[i])
        
        nums3.sort()
        
        nums1[:] = nums3

        return nums3

    
        