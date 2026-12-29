# tuple are immutable data types in python. 
# They are similar to lists but cannot be changed after creation. 
# Tuples can contain elements of different data types and are defined using parentheses ().

# tuple_example = (1, 2, 3, "Hello", 5.5)
# print(tuple_example)  # Output: (1, 2, 3, 'Hello', 5.5)
# print(type(tuple_example))  # Output: <class 'tuple'>

numbers = (10, 20,20,20, 30, 30,30,40, 50)

# print(numbers[1:4])
# print(numbers[::2])
# print(numbers[::-1])
numbers.count(20)
numbers.index(30)
print(numbers.count(20))  # Output: 1
print(numbers.index(30))  # Output: 4

