class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        res =[]
        dq =deque()

        for i in range(k):
            while len(dq)>0 and nums[dq[-1]]<=nums[i]:
                dq.pop()
            dq.append(i)
        
        for i in range(k,len(nums)):
            res.append(nums[dq[0]])

            while len(dq)>0 and dq[0]<=i-k:
                dq.popleft()
            
            while len(dq)>0 and nums[dq[-1]]<nums[i]:
                dq.pop()
            dq.append(i)

        res.append(nums[dq[0]])
        return res