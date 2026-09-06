"""
================================================================================
LC 001 — Two Sum
Tier: A (MUST DO) | Topic: Arrays
Target: Siemens, Capgemini, CarWale, TCS Digital, etc.
================================================================================

PROBLEM
-------
Given an array of integers `nums` and an integer `target`, return indices of the
two numbers such that they add up to `target`.

You may assume each input has exactly one solution, and you may not use the
same element twice. You can return the answer in any order.

Constraints:
  - 2 <= nums.length <= 10^4
  - -10^9 <= nums[i] <= 10^9
  - -10^9 <= target <= 10^9
  - Exactly one valid answer exists

EXAMPLES
--------
Input:  nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
Explanation: nums[0] + nums[1] = 2 + 7 = 9

Input:  nums = [3, 2, 4], target = 6
Output: [1, 2]

Input:  nums = [3, 3], target = 6
Output: [0, 1]

INTUITION / DIAGRAM
-------------------
For each number x, we need (target - x) to already have been seen.

  nums:   [2,  7,  11, 15]   target = 9
           |   |
           v   v
  need:    7   2  <- when we see 7, need=2 is already in map at index 0

  HashMap after scanning:
    2 -> 0
    (find 7: 9-7=2 is in map) => return [0, 1]

BRUTE FORCE
-----------
Check every pair (i, j) with i < j; if nums[i] + nums[j] == target, return.
Time: O(n^2) | Space: O(1)

OPTIMAL
-------
Pattern: HashMap (One-pass)
1. Create empty dict: value -> index
2. For each index i, compute need = target - nums[i]
3. If need is in map, return [map[need], i]
4. Else store nums[i] -> i
Time: O(n) | Space: O(n)

RELATED VARIATION
-----------------
LC 167 Two Sum II (sorted array) — use two pointers from both ends instead of a map.

INTERVIEW TIPS
--------------
- Clarify: one solution? same element twice? return indices or values?
- Mention sorting + two pointers loses original indices unless you track them.
- Edge: negatives, duplicates (e.g. [3,3], target 6).
- Follow-up: return all pairs / 3Sum / 4Sum.
================================================================================
"""

class Solution:
    # Brute Force
    def brute(self, nums, target):
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []

    # Optimal Solution
    def twoSum(self, nums, target): # nos are [2, 7, 11, 15] and target is 9
        d = {} # dict(HASHMAP) to store value -> index
        for i in range(len(nums)): # range=4, i=0,1,2,3
            need = target - nums[i]
            if need in d: # first iteration: need=7, not in d hence store 2 with index 0 in hashmap; second iteration: need=2, is in dict, return [0, 1]
                return [d[need], i]
            d[nums[i]] = i # store nums[i] with index i in hashmap example: d={2:0, 7:1, 11:2, 15:3}
        return []

    # Alias for optimal solution
    def optimal(self, nums, target):
        return self.twoSum(nums, target)


if __name__ == "__main__": # is it fine if we dont write this line? yes, it is fine, but it is a good practice to write this line to avoid running the test cases when the module is imported in another module.
    sol = Solution() # create an object of the Solution class
    assert sol.twoSum([2, 7, 11, 15], 9) == [0, 1] # assert is used to check if the output of the function is equal to the expected output, if not it will raise an AssertionError
    assert sol.brute([2, 7, 11, 15], 9) == [0, 1] # test case 1
    assert sol.twoSum([3, 2, 4], 6) == [1, 2] # test case 2
    assert sol.twoSum([3, 3], 6) == [0, 1] # test case 3
    # two check if the nums have more than one pair of numbers that add up to the target, we can use the following test case
    assert sol.twoSum([2, 3, 4, 5, 7], 9) in ([0, 4], [2, 3]) # test case 4
    print("LC001 Two Sum — all tests passed.")


