
# Demonstration of Built-in Data Types in Python

# Numeric Data Types
a = 100
b = 10.5
c = 2 + 3j

print("NUMERIC DATA TYPES")
print("Integer:", a, "| Type:", type(a))
print("Float:", b, "| Type:", type(b))
print("Complex:", c, "| Type:", type(c))

# Boolean Data Type
is_valid = True

print("\nBOOLEAN DATA TYPE")
print("Boolean:", is_valid, "| Type:", type(is_valid))

# String Data Type
name = "Python Programming"

print("\nSTRING DATA TYPE")
print("String:", name, "| Type:", type(name))

# Sequence Data Types
numbers = [10, 20, 30, 40]
coordinates = (10, 20, 30)
unique_numbers = range(5)

print("\nSEQUENCE DATA TYPES")
print("List:", numbers, "| Type:", type(numbers))
print("Tuple:", coordinates, "| Type:", type(coordinates))
print("Range:", unique_numbers, "| Type:", type(unique_numbers))

# Set Data Types
my_set = {10, 20, 30, 40}
frozen_set = frozenset({1, 2, 3})

print("\nSET DATA TYPES")
print("Set:", my_set, "| Type:", type(my_set))
print("Frozen Set:", frozen_set, "| Type:", type(frozen_set))

# Mapping Data Type
student = {
    "name": "Rahul",
    "age": 22,
    "course": "MCA"
}

print("\nMAPPING DATA TYPE")
print("Dictionary:", student, "| Type:", type(student))

# Binary Data Types
byte_data = bytes([65, 66, 67])
byte_array = bytearray([65, 66, 67])
memory_view = memoryview(byte_data)

print("\nBINARY DATA TYPES")
print("Bytes:", byte_data, "| Type:", type(byte_data))
print("Bytearray:", byte_array, "| Type:", type(byte_array))
print("Memoryview:", memory_view, "| Type:", type(memory_view))

# None Data Type
value = None

print("\nNONE DATA TYPE")
print("None:", value, "| Type:", type(value))
