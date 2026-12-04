# Closures - is a function object that has access to variables in it's lexical scope, even that scope is no linger available. 

# A closure in Python is a function that remembers variables from its outer (enclosing) function, even after the outer function has finished executing.
# In simple lang = when an inner function remembers the var from it's outer function, even after the outer function has finished it's execution. 

# =============== simple ex ====================

def outer_func():
    x=10
    def inner_func():
        print(x)
    
    return inner_func

inner = outer_func()
inner() # 10 
# ====================


def func_outer():
  a = 10 
  def inner_func():
    nonlocal a 
    a = a + 20
    return a

  return inner_func

c = func_outer()
print(c())




# =============== Tech with tim (Hard to understand ) ==============
def add(value) : 
    def inner_func(base):
        return base + value  
    
    return inner_func

basic = add(8) # here i'll be returned inner func 
print("basic->", basic.__name__) # see here "value" is already passed here & returned new func, & when we call that returned function "value" still available 
added_num = basic(5)
print("added_num->", added_num)



