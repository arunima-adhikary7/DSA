class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

       
        # for i in range(0,k):
        #     sum+=nums[i]

        
        
        # windowsum=sum(nums[:k])
        # maxsum=windowsum
        
        # for j in range(k,len(nums)):
        #     windowsum+=nums[j]   #j=5
        #     windowsum-=nums[j-k]   #j-k=5-4=1

        #     maxsum=max(maxsum,windowsum)
    
        # return maxsum/k

        w=sum(nums[:k])
        maxsum=w

        for i in range(k,len(nums)):
            w+=nums[i]
            w-=nums[i-k]

            maxsum=max(maxsum,w)
        
        return maxsum/k



        