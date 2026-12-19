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


