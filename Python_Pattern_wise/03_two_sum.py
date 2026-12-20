# Do any numbers add up to the target?
# Return True or False

nums= [8,3,11,5,7]
target= 12

# def has_pair_with_sum(nums, target):

#     for i in range(len(nums)):

#         for j in range(i+1, len(nums)):
#             if nums[i]+  nums[j] == target:
#                 return True
#     return False

# print(has_pair_with_sum(nums, target))




def has_pair_with_sum(nums,target):

    seen= set()

    for num in nums:
        compliment= target-num
        if compliment in seen:
            return True
        seen.add(num)

    return False

print(has_pair_with_sum(target,nums))
print(has_pair_with_sum([1,2,4],10))
print(has_pair_with_sum([6],12))


# Return the positions

def pair_indices(nums,target):
    index_of= {}

    for i, num in enumerate(nums):
        compliment= target-num
        if compliment in index_of:
            return[index_of[compliment],i]
        index_of[num]=i
    return []

print(pair_indices(nums,target))





