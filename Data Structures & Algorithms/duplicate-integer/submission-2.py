class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        duplicate = set()

        for number in nums:
            if number in duplicate:
                return True
            else:
                duplicate.add(number)
        
        return False