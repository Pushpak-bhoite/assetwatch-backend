from copy import copy, deepcopy

#1. With '=' this here a & b var are just pointing to same List object. It's not creating new full var
# it's just creating new reference to same obj
# Result: if i change anything in b then changes will be reflected in a 
a = [1,2,[9,6],3,4,5]
b = a 
a[2].append(9)
a[4] = 12
    
print("a", a)
print("b", b)

b[0] = 888   # here we r modifying existing list object which has 2 var references a & b, and as list is immutable they can be changed 
print("a", a)
print("b", b)
a = [] #here we are assigning new list obj reference to a 
print("a", a)
print("b", b)
print("======= shallow copy ===========")
#2. Duplicate the object, but only copies reference for nested objects. thus changes in nested objects affect both copies
i = [1,2,[9,6],3,4,5]
j = copy(i)
j[2].extend(['D','D','D',]) 
j[2]= 8
j[3]= 9
print('i', i)
print('j', j)

print("======= Deep copy ===========")
# 3. Creates fully independent copy, including all nested list objects
# deepcopy() means recursively copying mutable objects and their nested structures. It does not mean creating a completely new object for every single value.
x = [1,2,[9,6],3,4,5]
y = deepcopy(x)

print(x[2] is y[2]) # created different copied of nested list obj
y[2].append(6) # bt the internal int immutable objects are the same
print('x', x)
print('y', y)

print("===================== IMP ==========================")
# -------------------- IMP -------------------------
# why value comparison betn original[0] is new[0] is True even creating new deep copy 
#  This is because integers are immutable objects in Python, and deepcopy() doesn't necessarily create new copies of immutable objects.
# **** we create new list object, However int objects 9 n 8 don't need to be copied. They can be safely shared becoz integers are immutable. 
import copy

original = [9, 8]

new = copy.deepcopy(original)
# new = original


print(original is new)       # False
print(original[0] is new[0]) # True



import copy

original = [[1, 2], [3, 4]]

new = copy.deepcopy(original)

print(original is new)         # False
print(original[0] is new[0])   # False
print(original[0][0] is new[0][0])  # True

# Outer list: copied.
# Inner lists: copied.
# Integers: shared because they are immutable.

