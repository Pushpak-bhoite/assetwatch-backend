'''
Maximum Subarray Sum
Given an array of integers nums, write a function maxSubarraySum to find the maximum sum of a contiguous subarray within the array and return that maximum sum. The subarray must be contiguous, meaning that the elements must appear consecutively in the original array.

Ex:
Input: nums = [2, 3, -2, 4]  
Output: 7  
Explanation: Maximum sum is 2 + 3 + (-2) + 4 = 7.

Input: nums = [1, -1, -5, -4]  
Output: -1  
Explanation: The maximum sum is -1, which is the single element with the highest value.
'''
from typing import List

def max_subarray_sum(nums: List[int]) -> int:
    if not nums:
        return 0
    maxSum = max(nums)

    for i in range(len(nums)):
        arr_sum = 0
        for j in range(i, len(nums)):
            arr_sum += nums[j]
            if maxSum < arr_sum:
                maxSum = arr_sum     
    return maxSum

# debug your code below
# print(max_subarray_sum([-1, 2, -3, 4]))
# print(max_subarray_sum([1, -1, -5, -4]))
print(max_subarray_sum([3]))







#  This is optimized solution write, bruteforce by ur own 

def maxSubarraySum(nums):
  max_sum = nums[0]
  current_sum = nums[0]
  for i in range(1, len(nums)):
    current_sum = max(nums[i], current_sum + nums[i])
    if max_sum < current_sum :
      max_sum = current_sum
      
  return max_sum

  
print(maxSubarraySum([2, 3, -2, 4]))  # 7
print(maxSubarraySum([1, -1, -5, -4]))  # 1 
print(maxSubarraySum([2, -9, 7, 7, -9]))  # 14  ***************** best ex for understanding 

'''
2, -9, 7, 7, -9
'''

0, 