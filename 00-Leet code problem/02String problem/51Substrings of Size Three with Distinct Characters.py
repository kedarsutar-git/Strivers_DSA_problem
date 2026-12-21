'''
A string is good if there are no repeated characters.

Given a string s​​​​​, return the number of good substrings of length three in s​​​​​​.

Note that if there are multiple occurrences of the same substring, every occurrence should be counted.

A substring is a contiguous sequence of characters in a string.

 

Example 1:

Input: s = "xyzzaz"
Output: 1
Explanation: There are 4 substrings of size 3: "xyz", "yzz", "zza", and "zaz". 
The only good substring of length 3 is "xyz".
Example 2:

Input: s = "aababcabc"
Output: 4
Explanation: There are 7 substrings of size 3: "aab", "aba", "bab", "abc", "bca", "cab", and "abc".
The good substrings are "abc", "bca", "cab", and "abc".
 

Constraints:

1 <= s.length <= 100
s​​​​​​ consists of lowercase English letters.
'''
class Solution:
    def CountGoodSubstr(self,s: str) ->int:
        ans = []
        for i in range(len(s)):
            for j in range(1,len(s)+1):
                if len(s[i:j])==3:
                    ans.append(s[i:j])

        # return ans 
        count = 0
        for word in ans:
            if len(word) == len(set(word)):
                count += 1

        return count

s = "aababcabc"
object = Solution()
print(object.CountGoodSubstr(s))

'''
Time Complexity:O(n^2)
Space Complexity:O(n)
'''


# Using sliding window 

class Solution:
    def CountGoodSubstring(self,s:str):
        ans = []

        left = 0
        right = 2
        while(right < len(s)):
            ans.append(s[left : right+1])

            left += 1
            right += 1

        count = 0 
        for word in ans:
            if len(word) == len(set(word)):
                count  += 1

        return count
    

s = "aababcabc"
object = Solution()
print(object.CountGoodSubstring(s))

'''
Time Complexity:O(n)
Space Complexity:O(n)

'''