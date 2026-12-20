#Count how many times each page was visited
# then find the most visited pages

pages= ["home","cart","home","blog","cart","home"]

counts= {}

# for page in pages:
#     if page in counts:
#         counts[page]+=1
#     else:
#         counts[page]=1
# print(counts)

for page in pages:
    counts[page]=counts.get(page,0)+1
print(counts)


top_page= max(counts, key=counts.get)
print(top_page)


from collections import Counter
print(Counter(pages).most_common(1))

#First character that appears only once
s="swiss"

char_counts=Counter(s)
for ch in s:
    if char_counts[ch]==1:
        print(ch)
        break


# You are given a single string containing names of products sold, separated by spaces.
# Write a Python program to find the most frequently sold product and return it along with its frequency.

# If multiple products have the same highest frequency, return the one that comes first in alphabetical order.

def get_most_selling_product(sales: str) -> tuple[str, int]:
    products = sales.split()

    frequency = {}

    for product in products:
        frequency[product] = frequency.get(product, 0) + 1

    max_count = max(frequency.values())

    most_sold = sorted(
        product for product, count in frequency.items()
        if count == max_count
    )

    return (most_sold[0], max_count)

sales = "Laptop Fridge AC Laptop Fridge Mobile Laptop"

print(get_most_selling_product(sales))