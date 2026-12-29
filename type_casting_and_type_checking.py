# type() function ka use karke hum kisi bhi variable ka type check kar sakte hai

b = 'True'
b = bool(b) # type ko convert karne ke liye bool() ka use kiya jata hai
print(type(b))

a = 10
a = float(a) # type ko convert karne ke liye float() ka use kiya jata hai
print(type(a))

c = '34.4'
c = float(c) # type ko convert karne ke liye float() ka use kiya jata hai   
print(type(c))


# input() function ka use karke hum user se input le sakte hai aur uska type check kar sakte hai
user_input = bool(input("Enter a value: "))
print(type(user_input))

# user_value = input('enter a value: ')
# print(type(user_value))

