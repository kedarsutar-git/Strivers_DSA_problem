'''
Given an array nums and an integer k. An array is called nice if and only if it contains k odd numbers. Find the number of nice subarrays in the given array nums.

A subarray is continuous part of the array.

Example 1:
Input : nums = [1, 1, 2, 1, 1] , k = 3

Output : 2

Explanation : The subarrays with three odd numbers are

[1, 1, 2, 1]

[1, 2, 1, 1]

Example 2:
Input : nums = [4, 8, 2] , k = 1

Output : 0

Explanation : The array does not contain any odd number.
'''


class Solution:
    def CountNice(self,nums:list[int],k:int) ->int:
        count = 0
        for i in range(len(nums)):
            odd = 0
            for j in range(i,len(nums)):
                if nums[j] % 2 != 0:
                    odd += 1

                if odd == k:
                    count += 1

                if odd >k:
                    break

        return count

nums = [1, 1, 2, 1, 1]
k = 3
object = Solution()
print(object.CountNice(nums,k))


'''
Time Complexity:O(n^2)
Space Complexity:O(1)

'''


