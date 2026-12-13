print("===== numbers =====")
# in JAVA, variable is a name storage location!
# in Python, variable is named reference! barchasi obyekt refenciga ega

count = 10000
count_type = type(count)
# f bu yerda super string, $-kk emas
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)


print("===== strings =====")

# METHODS: upper() lower() title() find() replace() strip() split() count() startswith()

course = "AI Python FullStack"
result = type(course)
print(f"the result (1): {result}")

result = course.title()
print(f"the result (2): {result}")

result = course.upper()
print(f"the result (3): {result}")

result = course.replace("FullStack", "MasterClass")
print(f"the result (4): {result}")

# soz qaysi indeksdan boshlanadi -> 3 (topilmasa -1)
result = course.find("Python")
print(f"the result (5): {result}")

# boshidagi va oxiridagi bo'sh joylarni olib tashlaydi
result = "  AI Python  ".strip()
print(f"the result (6): {result}")

# bosh joy boyicha bolib, ro'yxat qiladi ->['AI', 'Python', 'FullStack']
result = course.split(" ")
print(f"the result (7): {result}")

result = course.count("t")               # "t" harfi necha marta uchraydi -> 2
print(f"the result (8): {result}")

result = course.startswith("AI")         # "AI" bilan boshlanadimi -> True
print(f"the result (9): {result}")


print("===== booleans=====")

# functions > type() input() bool() int() str()
y = input("Give your value for y: ")
print("y:", y)

result = y.isnumeric()
print(f"the input value is numeric: {result}")

print("===== TRUTHY va FALSY qiymatlar =====")
# TRUTHY vs FALSY value
# TRUTHY: True 100 -100 "MIT"
# FALSY: False 0 "" None

# or operatori istalgan qiymatidan biri truthy bolsa true qaytaradi
test_falsy = "" or False or None or 0 or 100
print("The test_falsy:", bool(test_falsy))

test_truthy = "MIT"
print("the test_truthy :", bool(test_truthy))
