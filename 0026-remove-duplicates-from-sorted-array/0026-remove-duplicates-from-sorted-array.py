class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        dup = []
        not_dup = []
        count=1
        for i in range(len(nums)-1):
            if nums[i]==nums[i+1]:
                dup.append(nums[i])
            else:
                not_dup.append(nums[i])
                count+=1
        not_dup.append(nums[-1])

        nums[:len(not_dup)] = not_dup
        return len(not_dup)
        