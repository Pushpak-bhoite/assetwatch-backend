# e.g. question- 
# write a program to find number of words in below string
# e.g. Questions- "One two three four, five SIX seven two eight nine ten TEN."

# Answer should be 12 even after adding the spaces as well
# Answer- variable = "One two three four, five SIX seven two eight nine ten TEN."
# val_list = variable.split(" ")

# def wording(val_list):
#     temp_val = {} 
#     for val in val_list:

#         temp_val[val] = temp_val.get(val, 0) + 1

#     return temp_val 

# print(wording(val_list))

# Please present your self with (2-3 different ways of) logics and show your genuinity.. That's only we expect


# =============================== ANS ====================================



string1 = "One two three  four, five , SIX seven two eight  nine ,ten TEN."

total_words = string1.lower().replace(",", "").replace(".", "").split()
print(total_words)
print(len(total_words))