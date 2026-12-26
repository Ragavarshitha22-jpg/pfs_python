Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
name="varshi tadepalli"
age=20
marks=99.75
print("name:{},age:{},marks:{:.2f}".format(name,age,marks))
SyntaxError: multiple statements found while compiling a single statement
name="varshi tadepalli"
age=20
marks=99.75
print("name:{},age:{},marks:{:.2f}".format(name,age,marks))
name:varshi tadepalli,age:20,marks:99.75
print("name:%s,age:%d,marks:%f"(name,age,marks))
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    print("name:%s,age:%d,marks:%f"(name,age,marks))
TypeError: 'str' object is not callable
>>> name="varshitha tadepalli"
>>> age=20
>>> marks=85.7
>>> print("name:%s,age:%d,marks:%f"(name,age,marks))
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    print("name:%s,age:%d,marks:%f"(name,age,marks))
TypeError: 'str' object is not callable
>>> name="varshitha tadepalli"
... age=20
... marks=85.7
... print("name:%s,age:%d,marks:%f"%(name,age,marks))
SyntaxError: multiple statements found while compiling a single statement
>>> name="varshitha tadepalli"
>>> age=20
>>> 
>>> marks:75.9
>>> print("name:%s,age:%d,marks:%f"%(name,age,marks))
name:varshitha tadepalli,age:20,marks:85.700000
>>> a=[20,30,40]
>>> print(a)
[20, 30, 40]
>>> a=[10,20,30]
>>> print(b[1])
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    print(b[1])
NameError: name 'b' is not defined
>>> a=[10,20,30]
>>> print(a[1])
20
>>> b=[50,70,30]
>>> print(b[-2])
70
>>> b=[50,60,36,89,67,56}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
>>> b=[60,45,30,25]
>>> print(b[-3])
45
