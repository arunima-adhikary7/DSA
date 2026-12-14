class Solution(object):
    def removeDuplicates(self, nums):

        l=0
        for i in range(1,len(nums)):
            if nums[l]!=nums[i]:
                l+=1
                nums[l]=nums[i]
        return l+1
        """
        :type nums: List[int]
        :rtype: int
        """
        