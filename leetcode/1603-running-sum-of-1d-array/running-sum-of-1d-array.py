class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:

        for i in range(1,len(nums)):
            nums[i]=nums[i]+nums[i-1]
        return nums










        # ans=[]
        # currsum=0
        # i=0
        # for i in nums:
        #     currsum+=i
        #     ans.append(currsum)
        # return ans

        # for i in range(1,len(nums)):
        #     nums[i]=nums[i]+nums[i-1]
        # return nums


            
        