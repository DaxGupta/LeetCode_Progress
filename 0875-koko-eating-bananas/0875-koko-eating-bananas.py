import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l,r = 1,max(piles)
        ans = r

        while l<=r:
            mid = (l+r)//2
            hours = sum(math.ceil(p/mid) for p in piles)

            if hours<=h:
                ans=mid
                r = mid-1
            else:
                l = mid+1
        
        return ans