''' OBJECTS
 (1) What nima
 (2) Iterable objects hamda RANGE
 (3) DICTIONARY
 (4) Error handling tiizimi
'''

import array  # package/module
import math  # package
from math import ceil
print("===== What is object =====")
# objectni state hamda propertilari bor
# Pythonda hamma narsa objectdir

print(type('Hello World!'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Paradigm kuchli > Functional Programming & OOP
# OOP 4 konsepsiyasi >
# Abstraction | Encapsulation |
#  Inheritence | Polimorphism
result1 = math.ceil(97.7)  # CALL
print("result1:", result1)

result2 = ceil(98.7)
print("result2:", result2)


print("===== Error handling system =====")
car_dict = dict(name="Tayota", year=2026, electric=True)

try:
    print("passed here")
    result = car_dict["origin"]
    print("result:", result)
except Exception as err:
    print("General Error:", err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")
