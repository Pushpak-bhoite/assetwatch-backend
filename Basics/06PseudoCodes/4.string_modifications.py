string = "hello"

string2 = ''.join(reversed(string)) 
string3 = string[::-1]
#** split("")	Raises ValueError (empty separator not allowed)
# so we need to use list()
# s1 = string[::-1] #slicing faster than reverse


string = "Pushpak"
arr = list(string)
i = 0 
j = len(arr) -1 
while i < j:
  arr[i], arr[j] = arr[j], arr[i]
  i+=1
  j-=1 

# ================================ Split ===============================

# string.split(separator, maxsplit)
string = "apple,banana,mango,orange"
arr = string.split(",", 2)  ## ['apple', 'banana', 'mango,orange']
print(arr)

print(string2)