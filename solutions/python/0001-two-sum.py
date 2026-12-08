class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Store each number's complement and index in a hash map.
        # If the current number matches a stored complement, return both indices.

        seen = {}
        for i, number in enumerate(nums):

            complement = target - number

            if number in seen:
                return [seen[number], i]
                
            seen[complement] = i

