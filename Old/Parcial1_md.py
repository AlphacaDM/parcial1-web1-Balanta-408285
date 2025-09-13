#1
A1 = set(range(-2, 9)) 
B1 = set(range(-5, 4))  

A2 = set(range(1, 8))  
B2 = set(range(9, 13))  

union_A1_B1 = A1.union(B1)
union_A2_B2 = A2.union(B2)

A3 = set([x for x in range(0, 7)]) 
B3 = set(range(1, 11))              

A4 = set([x for x in range(-1, 1)])  
B4 = set([x for x in range(-1, 0)])  

# 2
intersection_A3_B3 = A3.intersection(B3)
intersection_A4_B4 = A4.intersection(B4)

#3
A = {1, 3, frozenset({4, 5, 6}), frozenset({7})}
B = {3, 4, 5, 'b', 'c'}
C = {0, 'b', frozenset({'c'}), 2, 3, 4}
D = {frozenset({1}), frozenset({2}), frozenset({7}), 'b', 'c'}

union_A_B = A.union(B)
intersection_union_A_B_C = union_A_B.intersection(C)

intersection_A_B = A.intersection(B)
union_intersection_A_B_C = intersection_A_B.union(C)

intersection_D_C_B = D.intersection(C).intersection(B)

union_A_C_B = A.union(C.union(B))

intersection_C_D = C.intersection(D)
union_intersection_A_B_intersection_C_D = intersection_A_B.union(intersection_C_D)
#4
A5 = {1, 2, 3}
B5 = {3, 4, 1, 'b'}
C5 = {0, 'b', 2, 3}

difference_A5_B5 = A5.difference(B5)
difference_A5_C5 = A5.difference(C5)
difference_C5_B5 = C5.difference(B5)
difference_A5_C5_B5 = A5.difference(difference_C5_B5)
difference_A5_B5_A5_C5 = difference_A5_B5.difference(difference_A5_C5)
difference_A5_B5_A5 = difference_A5_B5.difference(A5)

print("Unión A1 y B1:", union_A1_B1)
print("Unión A2 y B2:", union_A2_B2)
print("Intersección A3 y B3:", intersection_A3_B3)
print("Intersección A4 y B4:", intersection_A4_B4)
print("(A ∪ B) ∩ C:", intersection_union_A_B_C)
print("(A ∩ B) ∪ C:", union_intersection_A_B_C)
print("D ∩ C ∩ B:", intersection_D_C_B)
print("A ∪ (C ∪ B):", union_A_C_B)
print("(A ∩ B) ∪ (C ∩ D):", union_intersection_A_B_intersection_C_D)
print("A - B:", difference_A5_B5)
print("A - C:", difference_A5_C5)
print("A - (C - B):", difference_A5_C5_B5)
print("(A - B) - (A - C):", difference_A5_B5_A5_C5)
print("(A - B) - A:", difference_A5_B5_A5)