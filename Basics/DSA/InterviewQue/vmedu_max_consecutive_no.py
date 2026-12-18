# Company - vmedulife
# Given an unsorted integer array, return the length of the longest consecutive sequence. Numbers i the sequence must increase by 1, but they do not need to be adjacent in the original array.

# Example: nums = [100, 4, 200, 1, 3, 2, 2]. Output: 4, because the longest sequence is [1, 2, 3, 4
# Write a working solution suitable for a large input array.
# Your solution must correctly handle duplicate values, negative numbers, and an empty array.


def longest_consecutive(nums):
    longest = 0 
    maxLen = 0
  
    for num in nums:
      cnt = 0
      current = num
      while current  in nums:
        print(current)
        cnt += 1 
        current += 1
        
      maxLen = max(maxLen, cnt)
        
    return maxLen

nums = [100, 4, 200, 1, 3, 2, 2]

print("result->",longest_consecutive(nums))  # 4

# ================================= Optimized ======================================






def longest_consecutive(nums):
    longest = 0 
    maxLen = 0
  
    for num in nums:
      cnt = 0
      current = num
      if current -1 in nums : # this line only helps for optimization 
          
          continue 
      while current  in nums:
        print(current)
        cnt += 1 
        current += 1
        
      maxLen = max(maxLen, cnt)
        
    return maxLen

nums = [100, 4, 200, 1, 3, 2, 2]

print("result->",longest_consecutive(nums))  # 4













