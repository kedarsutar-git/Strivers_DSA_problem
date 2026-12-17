'''
Given two string arrays words1 and words2, return the number of strings that appear exactly once in each of the two arrays.

 

Example 1:

Input: words1 = ["leetcode","is","amazing","as","is"], words2 = ["amazing","leetcode","is"]
Output: 2
Explanation:
- "leetcode" appears exactly once in each of the two arrays. We count this string.
- "amazing" appears exactly once in each of the two arrays. We count this string.
- "is" appears in each of the two arrays, but there are 2 occurrences of it in words1. We do not count this string.
- "as" appears once in words1, but does not appear in words2. We do not count this string.
Thus, there are 2 strings that appear exactly once in each of the two arrays.
Example 2:

Input: words1 = ["b","bb","bbb"], words2 = ["a","aa","aaa"]
Output: 0
Explanation: There are no strings that appear in each of the two arrays.
Example 3:

Input: words1 = ["a","ab"], words2 = ["a","a","a","ab"]
Output: 1
Explanation: The only string that appears exactly once in each of the two arrays is "ab".
 

Constraints:

1 <= words1.length, words2.length <= 1000
1 <= words1[i].length, words2[j].length <= 30
words1[i] and words2[j] consists only of lowercase English letters.
'''
class Solution:
    def countWords(self, nums1:list[str], nums2:list[str]) ->int:
        frq1 = {}
        frq2 = {}
        for char in nums1:
            if char in frq1:
                frq1[char] += 1

            else:
                frq1[char] = 1

        for char in nums2:
            if char in frq2:
                frq2[char] += 1

            else:
                frq2[char] = 1

      
        unique1 = []
        unique2 = []
        for key,value in frq1.items():
            if value == 1:
                unique1.append(key)

        for key,value in frq2.items():
            if value == 1:
                unique2.append(key)

        sortednum1 = sorted(unique1)
        sortednum2 = sorted(unique2)
        
        i = 0
        j = 0
        count = 0
      
        while(i<len(sortednum1) and j<len(unique2)):
            if sortednum1[i] == sortednum2[j]:
                
                count += 1
                i += 1
                j += 1

            elif sortednum1[i] < sortednum2[j]:
                i += 1

            else:
                j += 1
        return count

nums1 = ["a","ab"]
nums2 = ["a","a","a","ab"]
object = Solution()
print(object.countWords(nums1,nums2))


'''
Time Complexity:O(nlogn+mlogm)
Space complexity:O(n)
'''

