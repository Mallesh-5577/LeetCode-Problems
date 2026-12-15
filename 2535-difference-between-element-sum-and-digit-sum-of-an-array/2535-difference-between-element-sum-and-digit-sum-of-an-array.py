class Solution(object):
    def differenceOfSum(self, nums):
        el_sum = 0
        digit_sum = 0

        for i in range(len(nums)):
            el_sum = el_sum+nums[i]

            temp = nums[i]

            while temp>0:
                digit = temp%10
                digit_sum = digit_sum+digit
                temp = temp//10
        
        return el_sum-digit_sum
        