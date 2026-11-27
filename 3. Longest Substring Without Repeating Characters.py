class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        if len(s) == 1:
            return 1

        left = 0
        right = 0
        ans = 0
        hset = set()

        while right < len(s):
            c = s[right]
            while c in hset:
                hset.remove(s[left])
                left += 1
            hset.add(c)
            ans = max(ans, right-left+1)
            right+=1

        return ans

            