# append() method in Python is used to add an element to the end of a list. It modifies the original list by adding the specified element as the last item.
students = ["Alice", "Bob", "Charlie", "David", "Eva"]
students.append("Frank")  # Adds "Frank" to the end of the list
print(students)  # Output: ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank']

#sort() method in Python is used to sort the elements of a list in ascending order by default. It modifies the original list and does not return a new list.
numbers = [5, 2, 9, 1, 5, 6]
numbers.sort()  # Sorts the list in ascending order 
print(numbers)  # Output: [1, 2, 5, 5, 6, 9]

#insert() method in Python is used to insert an element at a specified position in a list. It shifts the elements to the right to accommodate the new element.
fruits = ["Apple", "Banana", "Cherry"]
fruits.insert(1, "Blueberry")  # Inserts "Blueberry" at index 1
print(fruits)  # Output: ['Apple', 'Blueberry', 'Banana', 'Cherry']

#reverse() method in Python is used to reverse the elements of a list in place. It modifies the original list and does not return a new list.
colors = ["Red", "Green", "Blue"]
colors.reverse()  # Reverses the list
print(colors)  # Output: ['Blue', 'Green', 'Red']

#pop() method in Python is used to remove and return an element from a list at a specified index. If no index is specified, it removes and returns the last item in the list.
animals = ["Cat", "Dog", "Elephant", "Fox"]
removed_animal = animals.pop(0)  # Removes and returns the element at index 1
print(removed_animal)  # Output: 'Dog'
print(animals)  # Output: ['Cat', 'Elephant', 'Fox']

#remove() method in Python is used to remove the first occurrence of a specified value from a list. If the value is not found, it raises a ValueError.
fruits = ["Apple", "Banana", "Cherry", "Apple"]
fruits.remove("Apple")  # Removes the first occurrence of "Apple"
print(fruits)  # Output: ['Banana', 'Cherry', 'Apple']

#clear() method in Python is used to remove all elements from a list, resulting in an empty list. It modifies the original list and does not return a new list.
numbers = [1, 2, 3, 4, 5]
numbers.clear()  # Clears all elements from the list
print(numbers)  # Output: []

#count() method in Python is used to count the number of occurrences of a specified value in a list. It returns an integer representing the count.
letters = ["a", "b", "c", "a", "b", "a"]
count_a = letters.count("a")  # Counts the occurrences of "a"
print(count_a)  # Output: 3

#copy() method in Python is used to create a shallow copy of a list. It returns a new list that contains the same elements as the original list.
original_list = [1, 2, 3, 4, 5]
copied_list = original_list.copy()  # Creates a shallow copy of the list
print(copied_list)  # Output: [1, 2, 3, 4, 5]
print(original_list is copied_list)  # Output: False (they are different objects)
print(original_list)

