# Total sales for each city
# Return dictionary: city -> Total

sales= [
    ("Delhi",20),
    ("Mumbai",15),
    ("Delhi",10),
    ("Jaipur",5),
    ("Mumbai",20),
]

# def total_by_city(sales):
#     totals= {}
#     for city,_ in sales:
#         if city not in totals:
#             totals[city]=0
#             for c, amount in sales:
#                 if c==city:
#                     totals[city] +=amount
#     return totals

# print(total_by_city(sales))



def total_by_city(sales):
    totals= {}

    for city, amount in sales:
        if city not in sales:
            totals[city]=0
        totals[city]+=amount

    return totals

print(total_by_city(sales))
print(total_by_city([]))


def best_by_city(sales):
    best= {}

    for city,amount in sales:
        if city not in best or amount > best[city]:
            best[city]=amount

    return best

print(best_by_city(sales))

#Pattern
#Group by key
#totals= {}

# for key,value in rows:
#     if key not in totals:
#         totals[key]=0

#     totals[key] +=value