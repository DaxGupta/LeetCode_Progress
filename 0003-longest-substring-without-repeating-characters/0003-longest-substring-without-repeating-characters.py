class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        maxlen=0
        left=0
        chset=set()

        for right in range(n):
            if s[right] not in chset:
                chset.add(s[right])
                maxlen=max(maxlen,right-left+1)
            else:
                while s[right] in chset:
                    chset.remove(s[left])
                    left+=1
                chset.add(s[right])
        
        return maxlen