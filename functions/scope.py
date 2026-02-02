"""
Function Scope - Where Variables Live

Variables inside functions have different scope than outside.
"""

# Global variable
global_var = "I am global"

def show_scope():
    # Local variable - only exists inside this function
    local_var = "I am local"
    print(local_var)
    print(global_var)  # Can access global variable

show_scope()
# print(local_var)  # This would cause an error!

# Modifying global variables
counter = 0

def increment():
    global counter  # Tell Python we want to modify the global variable
    counter += 1
    print(f"Counter: {counter}")

increment()
increment()
increment()

# Best practice: Return values instead of modifying globals
def increment_better(value):
    return value + 1

my_counter = 0
my_counter = increment_better(my_counter)
my_counter = increment_better(my_counter)
print(f"Better counter: {my_counter}")

# Nested functions
def outer():
    outer_var = "outer"
    
    def inner():
        inner_var = "inner"
        print(f"Inner can see: {outer_var}")
        print(f"Inner has: {inner_var}")
    
    inner()
    print(f"Outer has: {outer_var}")
    # print(inner_var)  # This would cause an error!

outer()
