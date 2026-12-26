Python 3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print("hello".replace("t","s"))
hello
>>> print("hello".replace("l","s"))
hesso
>>> text="python@123#"
>>> a=str.marketrans("","","@#")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    a=str.marketrans("","","@#")
AttributeError: type object 'str' has no attribute 'marketrans'. Did you mean '.maketrans' instead of '.marketrans'?
>>> text="python@123#"
>>> a=str.maketrans("","","@#")
>>> r=text.translate(a)
>>> print(r)
python123
>>> text="ragavarshitha@22"
>>> a=str.maketrans("","","raga@22)
...                 
SyntaxError: unterminated string literal (detected at line 1)
>>> a=str.maketrans("","","raga@22")
>>> r=text.translate(a)
>>> print(r)
vshith
