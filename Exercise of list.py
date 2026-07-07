 

def longest_consecutive(nums: list[int]) -> int:
    # Convert to set for O(1) membership lookups
    num_set = set(nums)
    longest_streak = 0

    for num in num_set:
        # Check if 'num' is the start of a sequence
        if (num - 1) not in num_set:
            current_num = num
            current_streak = 1

            # Incrementally look for the next consecutive numbers
            while (current_num + 1) in num_set:
                current_num += 1
                current_streak += 1

            # Record the largest sequence length found so far
            longest_streak = max(longest_streak, current_streak)

    return longest_streak

# Test the algorithm
print(longest_consecutive([100, 4, 200, 1, 3, 2]))  # Output: 4
print(longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # Output: 9

print("*********************")
def first_missing_positive(nums: list[int])->int:
	all_num=set(nums)
	number=1
	while number in all_num:
		number+=1
	return number
	
print(first_missing_positive([1, 2, 0]))          # Output: 3
print(first_missing_positive([3, 4, -1, 1]))       # Output: 2
print(first_missing_positive([7, 8, 9, 11, 12]))   # Output: 1

print("##############")

def intersection(nums1:list[int],nums2:list[int])->list[int]:
	first=set(nums1)
	second=set(nums2)
	common_elements=first&second
	return common_elements
	
print(intersection([1,2,2,1],[2,2]))
print(intersection([1,2,3,4],[4,5,6,7,1]))