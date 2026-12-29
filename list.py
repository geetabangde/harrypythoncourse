# list ek ordered collection of items which can be of any type. Lists are mutable, meaning that their contents can be changed after they are created. Lists are defined by enclosing a comma-separated sequence of items in square brackets [].
# like array me jaise store krte hai 
# list mutable hote hai isko hum chnage kr skte hai 

friends = ["Alice", "Bob", "Charlie", '34.34', 34, 34.34, True, False]
friends.append('dsdf')  
# list me append krne ke liye append method use krte hai list ke last me add hotahai 
friends.extend('geeta fsdfsd dsfsdddddddddddddddddddddddddddddddddddddddddddd')
# extend method me hum iterable object pass krte hai jaise string, list, tuple etc. 
# ye iterable object ke har ek element ko list me add kr deta hai

friends.pop(1)
print(friends)