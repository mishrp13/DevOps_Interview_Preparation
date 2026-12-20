# Remove the duplicates, but keep each ID
# In the order it first appeared

ids= [25,8,25,30,8,14,25]

seen= set()
result = []

for cid in ids:
    if cid not in seen:
        seen.add(cid)
        result.append(cid)

print(result)
print(list(dict.fromkeys(ids)))

# Keep only first event of each user

events = [("u1","home"),("u2","cart"),("u1","blog")]
seen_users= set()

for user, page in events:
    if user not in seen_users:
        seen_users.add(user)
        print(user,page)

# You are given a sorted array arr[] containing positive integers.
# Your task is to remove all duplicate elements from this array such that each element appears only once.
# Return an array containing these distinct elements in the same order as they appeared.


def remove_duplicates(arr: list[int]) -> list[int]:
	# Write your logic here
	
	seen= set()
	result= []
	
	for cid in arr:
		if cid not in seen:
			seen.add(cid)
			result.append(cid)
			
	return result


arr = [2, 2, 2, 2, 2]

# Function call
output = remove_duplicates(arr)

# Output
print(output)

