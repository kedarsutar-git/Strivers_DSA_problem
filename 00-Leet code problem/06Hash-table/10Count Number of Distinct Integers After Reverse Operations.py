'''
You are given an array nums consisting of positive integers.

You have to take each integer in the array, reverse its digits, and add it to the end of the array. You should apply this operation to the original integers in nums.

Return the number of distinct integers in the final array.

 

Example 1:

Input: nums = [1,13,10,12,31]
Output: 6
Explanation: After including the reverse of each number, the resulting array is [1,13,10,12,31,1,31,1,21,13].
The reversed integers that were added to the end of the array are underlined. Note that for the integer 10, after reversing it, it becomes 01 which is just 1.
The number of distinct integers in this array is 6 (The numbers 1, 10, 12, 13, 21, and 31).
Example 2:

Input: nums = [2,2,2]
Output: 1
Explanation: After including the reverse of each number, the resulting array is [2,2,2,2,2,2].
The number of distinct integers in this array is 1 (The number 2).
 

Constraints:

1 <= nums.length <= 105
1 <= nums[i] <= 106
'''
class Solution:
    def countNumber(self,nums:list[int]) ->int:
        ans = []
        ans = nums.copy()
        
        for i in range(len(nums)):
            ans.append(int(str(nums[i])[::-1]))

        return len(set(ans)) 

    

object = Solution()
nums = [1,13,10,12,31]
print(object.countNumber(nums))


'''
Time Complexity:O(n)
Space Complexity:O(1)
'''


# using Hash table 

class Solution:
    def countNumber(self,nums:list[int]) ->int:
        ans = nums.copy()
        for i in range(len(nums)):
            ans.append(int(str(nums[i])[::-1]))

        frq = {}
        for num in ans:
            if num in frq:
                frq[num] += 1

            else:
                frq[num] = 1
        count = 0
        for key,value in frq.items():
            if value >= 1:
                count += 1

        return count
nums = [1,13,10,12,31]
object = Solution()
print(object.countNumber(nums))



'''
Time Complexity:O(n)
Space Complexity:O(n)

'''