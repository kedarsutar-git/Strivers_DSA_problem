class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        ans = []
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):
                ans.append(s[i:j])

        return ans



s = "00110011"
object = Solution()
print(object.countBinarySubstrings(s))

