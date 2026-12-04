class Solution:
    def countSubstrings(self,s:str) -> int:
        count = 0
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):
                if s[i:j] == s[i:j][::-1]:
                    count += 1

        return count
    
s = "abc"
object = Solution()
print(object.countSubstrings(s))

'''
Time Complexity:O(n^2)
Space Complexity:O(1)

'''
