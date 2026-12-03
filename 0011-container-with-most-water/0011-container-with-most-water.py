class Solution:
    def maxArea(self, height: list[int]) -> int:
        if len(height)<2:
            return 0
        
        left=0
        right=len(height)-1

        maxprod=0

        while left<right:
            prod=(right-left)*(min(height[left],height[right]))
            maxprod = max(maxprod,prod)

            if height[left]>height[right]:
                right-=1
            elif height[right]>height[left]:
                left+=1
            else:
                left+=1
        
        return maxprod