class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        longest = 0
        for x in s:
            i=1
            if x-1 not in s:
                while x+1 in s:
                    i+=1
                    x+=1
            longest =max(longest,i)
        return longest
