'''
input: 
- integer array nums
- target k 

output:
- return a length (int value) of a subarray whose elements add up to k
- it has to be max length

constraints:

1 <= nums.length <= 200000
-10000 <= nums[i] <= 10000
-1000000000 <= k <= 1000000000


Input: nums = [2,-2,4,-1,2], k = 3
Output: 4

prefix sums

- we calculate a prefix sum array

[2,0,4,3,2] k = 3

3 - 3 = 0


[-3,2,1,-1] k = 1
[-3,-1,0,-1] -2
{0:-1,-3:0,-1:1,0:2,}


[2,-2,4,-1,2]
[2,0,4,3,5] k = 3

3-2 = 1
3-0 = 3
first {0:-1, 2:0, 4:2,4}


'''



class Solution:
    def maxSubArrayLen(self, nums: List[int], k: int) -> int:
        
        first = {0:-1}

        prefix = answer = 0
        for i, value in enumerate(nums):
            prefix += value

            if prefix - k in first:
                answer = max(answer, i - first[prefix - k])

            if prefix not in first:
                first[prefix] = i
        
        return answer




        
        
