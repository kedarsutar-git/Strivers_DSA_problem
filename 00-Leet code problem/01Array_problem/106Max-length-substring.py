'''
Given a string s, return the maximum length of a substring such that it contains at most two occurrences of each character.
 

Example 1:

Input:
s = "bcbbbcba"


Output: 4

Explanation:

The following substring has a length of 4 and contains at most two occurrences of each character: "bcbbbcba".
Example 2:

Input:
s = "aaaa"


Output: 2

Explanation:

The following substring has a length of 2 and contains at most two occurrences of each character: "aaaa".
 

Constraints:

2 <= s.length <= 100
s consists only of lowercase English letters.
'''

class Solution:
    def maximumLengthSubstring(self, nums: str) -> int:
        right ,left = 0,0
        maxlen = 0
        k = 2

        count_map = {}
        while(right<len(nums)):

            if nums[right] in count_map:
                count_map[nums[right]] += 1
            
            else:
                count_map[nums[right]] = 1
            
            while(count_map[nums[right]]>k):
                count_map[nums[left]] -=1
                left += 1

                
            if(count_map[nums[right]]<=k):

                length = right - left + 1

                maxlen = max(maxlen,length)

            right += 1
        return maxlen 


object = Solution()
nums = "aaaa"
print(object.maximumLengthSubstring(nums))

'''
Time Complexity:O(n)
Space Complexity:O(n)

'''