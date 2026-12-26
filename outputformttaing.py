Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#outputformatting
print("hello, python")
hello, python
print('single quotes work too')
single quotes work too
print(25)
25
print(3.14)
3.14
name = "varshitha"
age = 20
print(name)
varshitha
print(age)
20
#sep parameter
print("2025","01","15)
      
SyntaxError: unterminated string literal (detected at line 1)
print("2025","01","15")
2025 01 15
print("2025","01","15",sep="-")
2025-01-15
print("a","b","c",sep="***")
a***b***c
#end parameter and escape sequences
print("Hello", end="")
Hello
print("world")
world
print("Name\tAge")
Name	Age
print("varshi\t20")
varshi	20
print("Line 1\nLine 2")
Line 1
Line 2
#f-strings(formatted string literals)
name = "varshitha"
age = 20
prinf(f"My name is {name} and I am {age} years old.")
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    prinf(f"My name is {name} and I am {age} years old.")
NameError: name 'prinf' is not defined. Did you mean: 'print'?
>>> print(f"My name is {name} and I am {age} years old.")
My name is varshitha and I am 20 years old.
>>> print(f"Next year I will be {age + 1}.")
Next year I will be 21.
>>> #with user input (convert to int first):
>>> name = input("Enter name: ")
Enter name: raga varshitha
>>> age = int(input("Enter age: "))
Enter age: 20
>>> print(f"{name} is {age} years old")
raga varshitha is 20 years old
>>> #modulo(%)String formatting
>>> name = "varshitha"
>>> age = "20"
>>> price = 99.5678
>>> print("Name: %s,Age: %d" % (name, age))
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    print("Name: %s,Age: %d" % (name, age))
TypeError: format argument 2: %d requires a real number, not str
>>> name = "varshitha"
>>> age = 20
>>> price = 99.5678
>>> print("Name: %s,Age: %d" % (name, Age))
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    print("Name: %s,Age: %d" % (name, Age))
NameError: name 'Age' is not defined. Did you mean: 'age'?
>>> print("Name: %s, Age: %d" % (name, age))
Name: varshitha, Age: 20
>>> print("price: %f" % price)
price: 99.567800
>>> print("price: %.2f" % price)
price: 99.57
>>> #the str.format() method
>>> 
=================================================== RESTART: C:/Users/DELL/Desktop/pfs python/xyzc.py ===================================================
hello world
