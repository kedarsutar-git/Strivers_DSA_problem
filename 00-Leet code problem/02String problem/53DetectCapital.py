'''
We define the usage of capitals in a word to be right when one of the following cases holds:

All letters in this word are capitals, like "USA".
All letters in this word are not capitals, like "leetcode".
Only the first letter in this word is capital, like "Google".
Given a string word, return true if the usage of capitals in it is right.

 

Example 1:

Input:
word = "USA"

Output: true
Example 2:

Input:
word = "FlaG"

Output: false
 

Constraints:

1 <= word.length <= 100
word consists of lowercase and uppercase English letters.

'''

class Solution:
    def DetectCapital(self,word:str) ->bool:
        smallCount = 0
        CapitalCount = 0

        for char in word:
            if char>="A" and char<="Z":
                CapitalCount += 1

            if char >= "a" and char<= "z":
                smallCount += 1

        if CapitalCount == len(word):
            return True

        if smallCount == len(word):
            return True

        if word[0]>="A" and word[0]<="Z" and CapitalCount == 1 and smallCount == len(word) -1:
            return True

        return False

word = "TT"
object = Solution()
print(object.DetectCapital(word))

'''
Time Complexity:O(n)
Space Complexity:O(1)

'''
