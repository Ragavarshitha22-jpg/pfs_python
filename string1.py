Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#strings
s = "python"
print(s[0])
p
print(s[-1])
n
s[0] = "j"
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    s[0] = "j"
TypeError: 'str' object does not support item assignment
s[0]="J"
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    s[0]="J"
TypeError: 'str' object does not support item assignment
first = "Hello"
last="world"
print(first+""+last)
Helloworld
print(first + " " + last)
Hello world
print("Ha" * 3)
HaHaHa
print(sorted("hello"))
['e', 'h', 'l', 'l', 'o']
print(sorted("hello", reverse=True))
['o', 'l', 'l', 'h', 'e']
print(ord("A"))
65
print(ord("a"))
97
print(chr(65))
A
print("hi".center(10, "*"))
****hi****
print("hi".1just(10, "_"))
SyntaxError: invalid imaginary literal
print("hi".ljust(10, "_"))
hi________
print("hi".rjust(10,"-"))
--------hi
print("hi".ljust(10,"-"))
hi--------
print("42".zfill(5))
00042
print("22".zfill(10))
0000000022
t = "banana"
print(t.find("an"))
1
print(t.find("z"))
-1
print(t.index("n"))
2
print(t.rfind("a"))
5
>>> t.index("z")
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    t.index("z")
ValueError: substring not found
>>> #slicing
>>> s= "python"
>>> print(s[0:2])
py
>>> print(s[2:])
thon
>>> print(s[-3:])
hon
>>> print(s[::-1])
nohtyp
>>> print(s[10])
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    print(s[10])
IndexError: string index out of range
>>> s = "varshitha"
>>> print(s[0:2])
va
>>> print(s[2:])
rshitha
>>> print(s[-3:])
tha
>>> print(s[::-1])
ahtihsrav
>>> print(s[10])
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    print(s[10])
IndexError: string index out of range
>>> s="ragavarshitha"
>>> print(s[10])
t
>>> s="syamaladevi"
>>> print(s[10])
i
