class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest,maxlen=0,0
        arr=collections.Counter()

        for i in range(len(s)):
            arr[s[i]]+=1
            longest = max(longest,arr[s[i]])

            if maxlen-longest>=k:
                arr[s[i-maxlen]]-=1
            else:
                maxlen+=1
        
        return maxlen