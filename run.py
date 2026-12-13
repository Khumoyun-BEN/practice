# Dunder __ (yani double under) _builtin_, _init_

a = 256
print("a : ", a)
message = " Assalomu aleykum Ismoil aka, ishlariz yaxshimi ? "
print(message)

message = "PYTHON: Everything is object!"
print(message)

result = type(message)
print("result:", result)

'''  

 In Python, there are builtin tools:
 (1) TYPES > int float str list dict
 (2) FUNCTIONS > print() len() input() type() str() int()
 (3) CONSTANTS > True False None
 (4) MORE TYPES > bool tuple set range bytes
 (5) ITERATION > range() enumerate() zip() map() filter() sorted() reversed()
 (6) MATH > abs() round() min() max() sum() pow() divmod()
 (7) INSPECTION > dir() help() id() isinstance() hasattr() getattr() callable()
 
'''

# dir() — obyekt ichidagi barcha nomlar ro'yxatini qaytaradi
print(dir(__builtins__))
