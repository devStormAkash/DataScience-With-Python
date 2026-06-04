# Sets are unordered , mutable , collection of unique elements and varioud datatype except lists, dictionaries
s = {5,9,0,11,29,7}
print(s)
s.add(45)
print(s)
s.remove(11)
print(s)
# s.remove(5678)  it throws error as it is not present
s.discard(9)
print(s)
s.discard(4567) # If value not present then it does not throw error
s.pop() # POP out a random value
print(s)

# SET operations

# Define two sets
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

# Union: all elements from both sets (no duplicates)
union_set = set_a | set_b
print("Union:", union_set)  # {1, 2, 3, 4, 5, 6, 7, 8}
union_set2 = set_a.union(set_b)
print("Union:", union_set2)

# Intersection: elements common to both sets
intersection_set = set_a & set_b
print("Intersection:", intersection_set)  # {4, 5}
intersection_set2 = set_a.intersection(set_b)
print("Intersection:", intersection_set2)

# Difference: elements in set_a but not in set_b
difference_set = set_a - set_b
print("Difference (A - B):", difference_set)  # {1, 2, 3}
difference_set2 = set_a.difference(set_b)
print("Difference (A - B):", difference_set2)

# Symmetric Difference: elements in either set, but not both
symmetric_diff_set = set_a ^ set_b
print("Symmetric Difference:", symmetric_diff_set)  # {1, 2, 3, 6, 7, 8}
symmetric_diff_set2 = set_a.symmetric_difference(set_b)
print("Symmetric Difference:", symmetric_diff_set) 

# Subset check: is set_a a subset of set_b?
print("Is A subset of B?", set_a.issubset(set_b))  # False

# Superset check: is set_a a superset of set_b?
print("Is A superset of B?", set_a.issuperset(set_b))  # False

# Disjoint check: no common elements?
print("Are A and B disjoint?", set_a.isdisjoint(set_b))  # False
