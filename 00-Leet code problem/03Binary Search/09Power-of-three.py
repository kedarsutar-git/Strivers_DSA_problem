'''
Given an integer n, return true if it is a power of three. Otherwise, return false.

An integer n is a power of three, if there exists an integer x such that n == 3x.

 

Example 1:

Input: n = 27
Output: true
Explanation: 27 = 33
Example 2:

Input: n = 0
Output: false
Explanation: There is no x where 3x = 0.
Example 3:

Input: n = -1
Output: false
Explanation: There is no x where 3x = (-1).
 

Constraints:

-231 <= n <= 231 - 1
 

'''

class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        start = 0 
        end = n.bit_length()

        if n == 0:
            return False

        if n == -1:
            return False

        while(start<=end):
            mid  = start + (end-start)//2
            if 3**mid ==n:
                return True

            elif 3**mid >n:
                end = mid - 1

            elif 3**mid <n:
                start = mid + 1

        return False


n = 123
object = Solution()
print(object.isPowerOfThree(n))

'''
Time Complexity:O(n)
Space Complexity:O(1)

'''