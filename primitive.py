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
