'''
Given an alphanumeric string s, return the second largest numerical digit that appears in s, or -1 if it does not exist.

An alphanumeric string is a string consisting of lowercase English letters and digits.

 

Example 1:

Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
Example 2:

Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit. 
 

Constraints:

1 <= s.length <= 500
s consists of only lowercase English letters and digits.
'''

class Solution:
    def SecondLargest(self,s:str) ->int:
        ans = []
        for i in range(len(s)):
            if s[i] >= "a" and s[i] <= "z":
                continue

            else:
                ans.append(int(s[i]))

        if len(ans) == 0 or len(set(ans)) == 1:
            return -1

        Max = max(ans)
        secondMax = float("-inf")

        for i in range(len(ans)):
            if Max > secondMax:
                secondMax = max(ans[i],secondMax)

        return secondMax

object = Solution()
s = "qwertyui234566780876sdfgh"
print(object.SecondLargest(s))

'''
Time Complexity:O(n)
Space Complexity:O(n)

'''


