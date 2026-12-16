'''
Given a binary string s ​​​​​without leading zeros, return true​​​ if s contains at most one contiguous segment of ones. Otherwise, return false.

 if s[i-1] == s[i] =="1":
                count +=1

        if count > 0:
            return False
        return True
    

Example 1:

Input: s = "1001"
Output: false
Explanation: The string has two segments of size 1.
Example 2:

Input: s = "110"
Output: true
 

Constraints:

1 <= s.length <= 100
s[i]​​​​ is either '0' or '1'.
s[0] is '1'.
'''
class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        count = 0
        for i in range(1,len(s)):
            if s[i-1] =="0" and  s[i] == "1":
                count += 1

        if count < 1:
            return True
        return False

s = ""
object = Solution()
print(object.checkOnesSegment(s))


'''
Time Complexity:O(n)
Space Complexity:O(1)

'''